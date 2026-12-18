import contextlib
import io
import json
import os
from datetime import datetime, timezone, timedelta
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE / "scripts"))
import auditoria
from benchmark import measure
from local_scan import scan, status, LIMIT
from policy import CONTROLS, scope_for, evaluate, draft
from reports import seal, unseal, summarize, write_new
from cryptography.exceptions import InvalidTag


class TestV2(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name).resolve()
        self.root = self.base / "app"
        self.root.mkdir()
        self.sample = self.root / "app.txt"
        self.sample.write_text("texto")
        now = datetime.now(timezone.utc)
        self.scope = dict(project="demo", operator="ana", approver="bia", ticket="T1",
                          contact="equipe", mode="local-read", days=1, root=str(self.root),
                          start=(now-timedelta(hours=1)).isoformat(),
                          end=(now+timedelta(hours=1)).isoformat())
        self.result = scan(self.root)
        self.review = draft(self.scope, self.result)

    def complete(self):
        for key, c in self.review["controls"].items():
            c.update(state="NA" if key == "C17" else "PASS", owner="time", ref="DOC-"+key)

    def test_empty(self):
        self.sample.unlink()
        self.assertEqual(status(scan(self.root))[1], 2)

    def test_absent(self):
        self.assertEqual(status(scan(self.root/"nada"))[1], 3)

    def test_symlinks(self):
        outer = self.base/"outside"
        outer.write_text("senha="+"x"*20)
        self.sample.unlink()
        self.sample.symlink_to(outer)
        (self.root/"back").symlink_to(self.base, target_is_directory=True)
        r = scan(self.root)
        self.assertEqual((r["read"], r["skipped"], r["alerts"]), (0, 2, []))
        self.assertTrue(scan(self.root/"back")["error"])

    def test_special(self):
        os.mkfifo(self.root/"pipe")
        os.link(self.sample, self.base/"hardlink")
        self.assertEqual(scan(self.root)["skipped"], 2)

    def test_omitted(self):
        self.sample.write_bytes(b"x"*(LIMIT+1))
        (self.root/"image").write_bytes(b"\0")
        (self.root/"bad").write_bytes(b"\xff")
        self.assertEqual(scan(self.root)["skipped"], 3)

    def test_patterns(self):
        value = "FICTICIO"*3
        for name, line in [(".env", "SENHA="+value),
                           ("config.json", json.dumps({"password":value})),
                           ("dist/app.js", "token="+value),
                           ("file.pem", "-----BEGIN "+"PRIVATE KEY-----")]:
            p = self.root/name
            p.parent.mkdir(exist_ok=True)
            p.write_text(line)
        r = scan(self.root)
        self.assertEqual(len(r["alerts"]), 4)
        self.assertNotIn(value, json.dumps(r))

    def test_referencia_codigo_nao_e_segredo(self):
        (self.root/"app.py").write_text(
            'headers = {"x-api-key": self.chave}\n'
            'senha = corpo.get("senha", [""])[0]\n')
        self.assertEqual(scan(self.root)["alerts"], [])

    def test_scope(self):
        self.assertTrue(scope_for(self.scope, self.root, "ana"))
        for k, value in [("operator","outro"), ("days",0), ("mode","remote"),
                         ("approver","ANA"), ("root","/"), ("end",self.scope["start"])]:
            with self.assertRaises(PermissionError):
                scope_for(dict(self.scope, **{k:value}), self.root, "ana")

    def test_pending(self):
        self.assertEqual(evaluate(self.scope, self.result, self.review)[1], 2)
        self.complete()
        self.assertEqual(evaluate(self.scope, self.result, self.review)[1], 0)
        self.review["controls"]["C04"]["state"] = "NA"
        self.assertEqual(evaluate(self.scope, self.result, self.review)[1], 2)

    def test_invalid_review(self):
        self.complete()
        self.review["controls"]["C17"]["state"] = "PASS"
        with self.assertRaises(PermissionError):
            evaluate(self.scope, self.result, self.review)
        self.review["inventory"].append(dict.fromkeys(
            "category source purpose storage access retention recipient deletion owner".split(), "ref"))
        self.assertEqual(evaluate(self.scope, self.result, self.review)[1], 0)
        del self.review["controls"]["C01"]
        with self.assertRaises(PermissionError):
            evaluate(self.scope, self.result, self.review)

    def test_changed(self):
        self.sample.write_text("versão nova")
        with self.assertRaises(PermissionError):
            evaluate(self.scope, scan(self.root), self.review)

    def test_history(self):
        self.complete()
        c = self.review["controls"]["C01"]
        def report(previous=None):
            state = evaluate(self.scope, self.result, self.review)[0]
            return summarize(self.scope, self.result, self.review, state, previous)
        failure = dict(state="FAIL", severity="HIGH", confidence="HIGH", due="2030-01-01")
        c.update(failure)
        a = report()
        self.assertEqual(a["verdict"], "FINDINGS")
        c.update(state="PASS",severity="",confidence="",due="")
        b = report(a)
        self.assertEqual(b["controls"]["C01"]["transition"], "corrigido")
        self.assertIsNotNone(b["mttr_hours"])
        c.update(failure)
        self.assertEqual(report(b)["controls"]["C01"]["transition"], "reaberto")

    def test_expiration_and_tamper(self):
        phrase = "x"*20
        raw = seal(b"test", phrase, 1)
        with self.assertRaises(PermissionError):
            unseal(raw, phrase)
        self.assertEqual(unseal(raw, phrase, expired=True), b"test")
        with self.assertRaises(InvalidTag):
            unseal(raw[:-1]+bytes([raw[-1]^1]), phrase, expired=True)

    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):
            write_new(self.sample, b"unexpected")
        self.assertEqual(self.sample.read_text(), "texto")

    def test_requires_arguments(self):
        r = subprocess.run([sys.executable, "-I", BASE/"scripts/pentest-autorizado.py"],
                           capture_output=True)
        self.assertEqual(r.returncode, 2)

    def test_catalog(self):
        self.assertEqual(len(CONTROLS), 30)
        for k, item in CONTROLS.items():
            self.assertIn(k, (BASE/item["modulo"]).read_text())

    def test_benchmark(self):
        r = measure({"a":True, "b":False}, [{"answers":{"b":True}, "cost":1,"seconds":2}])
        self.assertEqual((r["fp"], r["fn"], r["coverage"]), (1,1,0.5))

    def test_end_to_end(self):
        def cli(*args, expected=0):
            output = io.StringIO()
            with patch.object(sys, "argv", ["audit"]+list(map(str,args))), \
                 patch.object(auditoria, "password", return_value="z"*20), \
                 contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                self.assertEqual(auditoria.main(), expected, output.getvalue())
            return output.getvalue().strip()
        key = self.base/"keys"
        pub = cli("chave", key)
        def sign(doc, name):
            p = self.base/name
            p.write_text(json.dumps(doc))
            out = self.base/(name+".signed")
            cli("assinar",key/"assinatura.priv",p,out)
            return out
        scope = sign(self.scope, "scope")
        params = [self.root, scope, "ana", pub]
        cli("rascunho", *params, self.base/"draft")
        self.assertEqual(json.loads((self.base/"draft").read_text()), self.review)
        self.complete()
        review = sign(self.review, "review")
        out = self.base/"audit.enc"
        cli("revisar", *params, out, review)
        self.assertEqual(out.stat().st_mode & 0o777, 0o600)
        self.assertNotIn(b"APPROVED", out.read_bytes())
        folder = self.base/"open"
        cli("abrir", out, folder)
        self.assertEqual(len(list(folder.iterdir())), 6)
        self.assertTrue((folder/"executivo.pdf").read_bytes().startswith(b"%PDF"))
        self.assertEqual(json.loads((folder/"resultado.sarif").read_text())["version"], "2.1.0")
        cli("descartar", out, expected=4)
        expired = self.base/"expired.enc"
        expired.write_bytes(seal(unseal(out.read_bytes(),"z"*20), "z"*20, 1))
        cli("descartar", expired)
        self.assertFalse(expired.exists())
        scope.write_text(scope.read_text().replace("demo", "changed"))
        cli("revisar", *params, self.base/"tampered.enc", review, expected=4)
