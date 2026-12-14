"""Verificação local. Rode a partir de uma instalação confiável."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from local_scan import scan, status

if __name__ == "__main__":
    import json
    result = scan(sys.argv[1] if len(sys.argv) == 2 else "." if len(sys.argv) == 1 else "")
    label, code = status(result)
    print(json.dumps(dict(result, status=label), ensure_ascii=True))
    sys.exit(code)
