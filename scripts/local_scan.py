"""Leitura local POSIX com descritores relativos. Nunca retorna conteúdo."""
import hashlib
import os
import re
import stat
from pathlib import Path

LIMIT = 1_000_000
MAX_FILES = 25000
BUDGET = 250_000_000
EXCLUDE = {".git", ".venv", "venv", "node_modules", "__pycache__", "vendor"}
PADROES = [
    ("chave privada (PEM)", re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("token GitHub", re.compile(r"\b(ghp|gho|github_pat)_[A-Za-z0-9_]{20,}\b")),
    ("chave OpenAI/IA (sk-)", re.compile(r"\bsk-(proj-)?[A-Za-z0-9_-]{20,}\b")),
    ("chave Google API", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("secret key Stripe", re.compile(r"\b(sk|rk)_live_[0-9a-zA-Z]{16,}\b")),
    ("JWT", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    ("atribuição de segredo", re.compile(
        r"""(?i)\b(api[_-]?key|secret|password|senha|token|service[_-]?role)\b["']?\s*[:=]\s*(["']?[^\s"',;{}]{8,})""")),
    ("URL com senha embutida", re.compile(r"\b\w+://[^/\s:'\"]+:[^/\s@'\"]+@")),
]


# Omissões esperadas não bloqueiam o parecer: binário/imagem/PDF não é código
# nem configuração, e todo repositório real tem. O que bloqueia é omissão
# suspeita (link, especial, ilegível, orçamento, mudança durante a leitura).
EXPECTED_SKIPS = {"binary"}


def status(result):
    if result["error"]:
        return "ERROR", 3
    suspicious = result["skipped"] - result.get("skipped_expected", 0)
    if suspicious or not result["read"]:
        return "INCOMPLETE", 2
    if result["alerts"]:
        return "FINDINGS", 1
    return "NO_MATCH", 0


def scan(root, *, snapshot=None):
    r = dict(read=0, skipped=0, skipped_expected=0, excluded_dirs=0, bytes=0, error=False,
             reasons={}, alerts=[], signals=[], manifests=[])
    digest = hashlib.sha256()
    def skip(reason):
        r["skipped"] += 1
        if reason in EXPECTED_SKIPS:
            r["skipped_expected"] += 1
        r["reasons"][reason] = r["reasons"].get(reason, 0) + 1

    def inspect_file(parent, name, location):
        info = os.stat(name, dir_fd=parent, follow_symlinks=False)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            return skip("link_or_special")
        if info.st_size > LIMIT:
            return skip("size")
        fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
        with os.fdopen(fd, "rb") as stream:
            actual = os.fstat(fd)
            if not os.path.samestat(info, actual) or actual.st_nlink != 1:
                return skip("changed")
            data = stream.read(LIMIT + 1)
        r["bytes"] += len(data)
        if len(data) > LIMIT or len(data) != info.st_size:
            return skip("changed")
        if b"\0" in data:
            return skip("binary")
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            return skip("binary")
        if snapshot is not None:
            destination = snapshot / location
            destination.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
            with destination.open("xb") as output:
                output.write(data)
        r["read"] += 1
        digest.update(hashlib.sha256(location.encode()).digest())
        digest.update(hashlib.sha256(data).digest())
        if name in {"requirements.txt", "package.json", "pyproject.toml", "go.mod",
                    "Cargo.toml", "package-lock.json", "Dockerfile", "firebase.json"}:
            r["manifests"].append(location)
        for signal in ("firebase", "supabase", "openai", "gemini", "stripe", "webhook"):
            if signal not in r["signals"] and signal in text.lower():
                r["signals"].append(signal)
        for number, line in enumerate(text.splitlines(), 1):
            for index, (label, pattern) in enumerate(PADROES, 1):
                match = pattern.search(line)
                if match and index == 8:
                    # Referência a variável/código (self.chave, corpo.get(...))
                    # não é segredo literal; valor entre aspas continua alertando.
                    valor = match.group(2)
                    if not valor.startswith(("'", '"')) and ("." in valor or "(" in valor):
                        continue
                if match:
                    if len(r["alerts"]) >= 1000:
                        return skip("alert_limit")
                    r["alerts"].append(dict(path=location, line=number,
                                            rule=f"S{index:02}", kind=label))
                    break

    if not root or os.name != "posix" or not hasattr(os, "O_NOFOLLOW"):
        r["error"] = True
        return r
    try:
        directory = Path(root)
        if directory.is_symlink() or not directory.is_dir():
            raise ValueError
        base = directory.resolve(strict=True)
        def failed(_):
            skip("directory")
        for folder, dirs, files, fd in os.fwalk(base, onerror=failed, follow_symlinks=False):
            for d in sorted(dirs):
                try:
                    mode = os.stat(d, dir_fd=fd, follow_symlinks=False).st_mode
                    if not stat.S_ISDIR(mode):
                        dirs.remove(d)
                        skip("link_or_special")
                    elif d in EXCLUDE:
                        dirs.remove(d)
                        r["excluded_dirs"] += 1
                    elif len(Path(folder).relative_to(base).parts) >= 60:
                        dirs.remove(d)
                        skip("depth")
                except OSError:
                    dirs.remove(d)
                    skip("directory")
            dirs.sort()
            for name in sorted(files):
                if r["read"] + r["skipped"] >= MAX_FILES or r["bytes"] >= BUDGET:
                    skip("budget")
                    return r
                try:
                    location = str((Path(folder) / name).relative_to(base))
                    location.encode("utf-8")
                    inspect_file(fd, name, location)
                except (OSError, UnicodeError):
                    skip("unreadable")
    except (OSError, ValueError, RecursionError):
        r["error"] = True
    r["digest"] = digest.hexdigest()
    return r
