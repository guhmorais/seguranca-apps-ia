import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone, timedelta

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

scripts = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(scripts))
from policy import canonical


class LocalTools(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.root = self.home / "app"
        self.root.mkdir()
        (self.root / "item.txt").write_text("texto")
        (self.home / "rules.yml").write_text("rules: []")
        now = datetime.now(timezone.utc)
        scope = dict(root=str(self.root), project="demo", operator="a", approver="b",
                     contact="c", ticket="t", mode="local-read", days=5,
                     start=(now-timedelta(hours=1)).isoformat(),
                     end=(now+timedelta(hours=1)).isoformat())
        key = Ed25519PrivateKey.generate()
        doc = dict(body=scope, signature=key.sign(canonical(scope)).hex())
        (self.home / "scope").write_bytes(canonical(doc))
        self.args = [sys.executable, "-I", scripts/"pentest-autorizado.py", "--alvo", self.root,
                     "--operador", "a", "--escopo", self.home/"scope", "--confirmo-autorizacao",
                     "--chave-publica", key.public_key().public_bytes_raw().hex(),
                     "--regras", self.home/"rules.yml", "--cache-trivy", self.home]

    def fake(self, name, payload):
        program = self.home / name
        program.write_text(f"#!{sys.executable}\nimport sys, pathlib\n"
                           "assert (pathlib.Path(sys.argv[-1])/'item.txt').read_text() == 'texto'\n"
                           f"assert sys.argv[-1] != {str(self.root)!r}\n"
                           "print('conteudo-reservado', file=sys.stderr)\n"
                           f"print({payload!r})\n")
        program.chmod(0o700)

    def invoke(self, *args):
        result = subprocess.run(self.args + list(args), capture_output=True, text=True,
                                env=dict(os.environ, HOME=str(self.home), PATH=str(self.home)),
                                timeout=20)
        self.assertNotIn("conteudo-reservado", result.stdout+result.stderr)
        return result

    def test_simulation(self):
        self.assertEqual(json.loads(self.invoke().stdout)["state"], "SIMULATION")

    def test_local(self):
        (self.root/"item.txt").write_text("senha="+"ficticio"*3)
        r = self.invoke("--executar", "--ferramentas", "scan-segredos")
        self.assertEqual(r.returncode, 1)
        self.assertNotIn("ficticio", r.stdout)

    def test_aggregate(self):
        self.fake("semgrep", json.dumps(dict(results=[], paths={"scanned":["item.txt"]})))
        self.fake("trivy", json.dumps(dict(SchemaVersion=2, Results=[{"Secrets":["conteudo-reservado"]}])))
        out = self.home / "summary"
        r = self.invoke("--executar", "--saida", out)
        self.assertEqual(r.returncode, 1, r.stderr)
        summary = (out/"resumo.json").read_text()
        self.assertEqual(summary, r.stdout.strip())
        self.assertEqual(json.loads(summary)["tools"]["trivy"]["alerts"], 1)

    def test_missing(self):
        self.assertEqual(self.invoke("--executar").returncode, 2)

    def test_invalid(self):
        self.fake("semgrep", "conteudo-reservado")
        self.assertEqual(self.invoke("--executar").returncode, 3)

    def test_denied(self):
        for option in (["--operador","b"], ["--ferramentas","invalida"], ["--saida",self.root/"out"]):
            self.assertEqual(self.invoke("--executar", *option).returncode, 4)
