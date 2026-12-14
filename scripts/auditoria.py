"""CLI de revisão offline. Use python3 -I scripts/auditoria.py --help."""
import argparse
import getpass
import io
import json
import os
from pathlib import Path
import sys
import warnings
import zipfile
from datetime import datetime, timezone

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.exceptions import InvalidTag
from local_scan import scan, status
from policy import canonical, draft, evaluate, require, scope_for, verify
from reports import bundle, private_folder, read_previous, seal, summarize, unseal, write_new


def password(confirm=False):
    warnings.simplefilter("error", getpass.GetPassWarning)
    value = getpass.getpass("Frase privada (16+ caracteres): ")
    require(len(value) >= 16 and (not confirm or value == getpass.getpass("Repita: ")))
    return value


def load(path):
    require(path.is_file() and not path.is_symlink() and path.stat().st_size < 2_000_000)
    return json.loads(path.read_text(encoding="utf8"))


def parse():
    parser = argparse.ArgumentParser(description=__doc__)
    cmds = parser.add_subparsers(dest="action", required=True)
    cmds.add_parser("chave").add_argument("folder", type=Path)
    p = cmds.add_parser("assinar")
    p.add_argument("key", type=Path)
    p.add_argument("document", type=Path)
    p.add_argument("out", type=Path)
    for name in ("rascunho", "revisar"):
        p = cmds.add_parser(name)
        p.add_argument("root", type=Path)
        p.add_argument("scope", type=Path)
        p.add_argument("operator")
        p.add_argument("public", help="Chave pública confiável em hexadecimal")
        p.add_argument("out", type=Path)
        if name == "revisar":
            p.add_argument("review", type=Path)
            p.add_argument("--previous", type=Path)
    for name in ("abrir", "descartar"):
        p = cmds.add_parser(name)
        p.add_argument("archive", type=Path)
        if name == "abrir":
            p.add_argument("folder", type=Path)
    return parser.parse_args()


def run(args):
    action = args.action
    if action == "chave":
        key = Ed25519PrivateKey.generate()
        # A chave é independente da validade de cada relatório.
        encrypted = seal(key.private_bytes_raw(), password(True), 2**63 - 1)
        path = private_folder(args.folder)
        write_new(path / "assinatura.priv", encrypted)
        print(key.public_key().public_bytes_raw().hex())
        return 0
    if action == "assinar":
        body = load(args.document)
        key_bytes = unseal(args.key.read_bytes(), password())
        key = Ed25519PrivateKey.from_private_bytes(key_bytes)
        write_new(args.out, canonical(dict(body=body, signature=key.sign(canonical(body)).hex())))
        return 0
    if action in ("abrir", "descartar"):
        path = args.archive
        require(path.suffix == ".enc" and not path.is_symlink() and path.is_file())
        info = path.stat()
        raw = unseal(path.read_bytes(), password(), expired=action == "descartar")
        read_previous(raw)
        if action == "descartar":
            require(os.path.samestat(info, path.lstat()))
            path.unlink()
        else:
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                folder = private_folder(args.folder)
                for name in ("auditoria.json", "controles.csv", "executivo.pdf",
                             "painel.html", "resultado.sarif", "tecnico.md"):
                    write_new(folder / name, z.read(name))
        return 0
    scope = verify(load(args.scope), args.public)
    scope_for(scope, args.root, args.operator)
    for path in [args.scope, args.out, getattr(args, "review", None),
                 getattr(args, "previous", None)]:
        if path:
            require(not path.resolve().is_relative_to(args.root.resolve()))
    result = scan(args.root)
    if result["error"]:
        return 3
    if action == "rascunho":
        write_new(args.out, canonical(draft(scope, result)))
        print("Rascunho criado. Estado local:", status(result)[0])
        return status(result)[1]
    require(args.out.suffix == ".enc")
    review = verify(load(args.review), args.public)
    label, code = evaluate(scope, result, review)
    previous = None
    if args.previous:
        previous = read_previous(unseal(args.previous.read_bytes(), password()))
    phrase = password(True)
    scope_for(scope, args.root, args.operator)
    report = summarize(scope, result, review, label, previous)
    encrypted = seal(bundle(report), phrase, report["expires"])
    scope_for(scope, args.root, args.operator)
    write_new(args.out, encrypted)
    print(label, "Cobertura:", report["coverage"], "% | Candidatos:", len(result["alerts"]))
    return code


def main():
    try:
        return run(parse())
    except PermissionError:
        print("BLOCKED: confira assinatura, política, validade e diretórios.", file=sys.stderr)
        return 4
    except (ValueError, KeyError, OSError, TypeError, InvalidTag, zipfile.BadZipFile,
            EOFError, getpass.GetPassWarning, OverflowError, AttributeError):
        print("ERROR: entrada, chave ou arquivo inválido. Nenhum parecer emitido.", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
