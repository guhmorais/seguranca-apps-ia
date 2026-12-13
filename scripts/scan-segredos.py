#!/usr/bin/env python3
"""Scanner básico de segredos — somente leitura, código original.

Varre um diretório procurando padrões comuns de segredo vazado e imprime
arquivo:linha e o TIPO do segredo, nunca o valor. Não é prova de segurança:
falso negativo é comum; falso positivo também. Use como primeira passada.

Uso: python3 scan-segredos.py [diretório]   (padrão: diretório atual)
Saída: uma linha por achado; código de saída 1 se houver achado, 0 se não.
"""
import os
import re
import sys

PADROES = [
    ("chave privada (PEM)", re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("token GitHub", re.compile(r"\b(ghp|gho|github_pat)_[A-Za-z0-9_]{20,}\b")),
    ("chave OpenAI/IA (sk-)", re.compile(r"\bsk-(proj-)?[A-Za-z0-9_-]{20,}\b")),
    ("chave Google API", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("secret key Stripe", re.compile(r"\b(sk|rk)_live_[0-9a-zA-Z]{16,}\b")),
    ("JWT", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    ("atribuição de segredo", re.compile(
        r"(?i)\b(api[_-]?key|secret|password|senha|token|service[_-]?role)\b"
        r"\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
    ("URL com senha embutida", re.compile(r"\b\w+://[^/\s:'\"]+:[^/\s@'\"]+@")),
]

IGNORAR_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__",
                "dist", "build", ".next", "vendor"}
EXT_TEXTO = {".js", ".ts", ".tsx", ".jsx", ".py", ".rb", ".php", ".java",
             ".go", ".json", ".yml", ".yaml", ".toml", ".env", ".md", ".txt",
             ".sh", ".html", ".vue", ".svelte", ".cfg", ".ini"}
MAX_BYTES = 1_000_000


def varrer(raiz):
    achados = []
    for dirpath, dirnames, filenames in os.walk(raiz):
        dirnames[:] = [d for d in dirnames if d not in IGNORAR_DIRS]
        for nome in filenames:
            caminho = os.path.join(dirpath, nome)
            ext = os.path.splitext(nome)[1].lower()
            if ext not in EXT_TEXTO and not nome.startswith(".env"):
                continue
            try:
                if os.path.getsize(caminho) > MAX_BYTES:
                    continue
                with open(caminho, encoding="utf-8", errors="ignore") as f:
                    for n, linha in enumerate(f, 1):
                        for tipo, regex in PADROES:
                            if regex.search(linha):
                                achados.append((caminho, n, tipo))
                                break
            except OSError:
                continue
    return achados


def main():
    raiz = sys.argv[1] if len(sys.argv) > 1 else "."
    achados = varrer(raiz)
    for caminho, linha, tipo in achados:
        print(f"{caminho}:{linha}  [{tipo}]")
    if achados:
        print(f"\n{len(achados)} possível(is) segredo(s). "
              "Confira cada um; se for real e já foi compartilhado/versionado, rotacione.")
        return 1
    print("Nenhum padrão de segredo encontrado (isso não garante ausência).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
