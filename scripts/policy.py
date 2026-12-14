"""Política de revisão documental assinada, limitada à árvore local."""
import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.exceptions import InvalidSignature

from local_scan import status

MATRIX = Path(__file__).resolve().parents[1] / "controles.csv"
with MATRIX.open(encoding="utf8") as fh:
    CONTROLS = {row["id"]: row for row in csv.DictReader(fh)}
if set(CONTROLS) != {f"C{i:02}" for i in range(1, 31)}:
    raise ValueError("Matriz incompleta")

SEVERITIES = ("LOW", "MEDIUM", "HIGH", "CRITICAL")


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                      separators=(",", ":")).encode()


def identifier(value):
    return isinstance(value, str) and re.fullmatch("[A-Za-z0-9][A-Za-z0-9_.-]{0,47}", value)


def require(condition):
    if not condition:
        raise PermissionError("Política não atendida")


def verify(blob, trusted):
    key = bytes.fromhex(trusted)
    try:
        Ed25519PublicKey.from_public_bytes(key).verify(
            bytes.fromhex(blob["signature"]), canonical(blob["body"]))
    except InvalidSignature:
        raise PermissionError("Assinatura inválida") from None
    return blob["body"]


def scope_for(scope, root, operator, now=None):
    now = now or datetime.now(timezone.utc)
    require(set(scope) == {"project", "operator", "approver", "contact", "ticket",
                           "root", "start", "end", "days", "mode"})
    require(all(identifier(scope[k]) for k in ("project", "operator", "approver",
                                               "contact", "ticket")))
    require(scope["mode"] == "local-read" and scope["operator"] == operator)
    require(scope["approver"].casefold() != operator.casefold())
    require(not root.is_symlink() and root.is_dir() and str(root.resolve()) == scope["root"])
    require(type(scope["days"]) is int and 1 <= scope["days"] <= 90)
    start, end = (datetime.fromisoformat(scope[k]) for k in ("start", "end"))
    require(start.tzinfo and end.tzinfo and start <= now < end)
    return scope


def draft(scope, result):
    return {"scope": hashlib.sha256(canonical(scope)).hexdigest(),
            "digest": result["digest"], "inventory": [],
            "controls": {k: {"state": "PENDING", "ref": "", "severity": "",
                              "confidence": "", "owner": "", "due": ""}
                         for k in CONTROLS}}


def evaluate(scope, result, review):
    from datetime import date
    template = draft(scope, result)
    require(set(review) == set(template))
    require(all(review[k] == template[k] for k in ("scope", "digest")))
    controls = review["controls"]
    require(set(controls) == set(CONTROLS))
    for key, item in controls.items():
        require(set(item) == set(template["controls"][key]))
        state = item["state"]
        require(state in ("PASS", "FAIL", "NA", "PENDING"))
        if state != "PENDING":
            require(identifier(item["ref"]) and identifier(item["owner"]))
        else:
            require(item == template["controls"][key])
        if state == "FAIL":
            require(item["severity"] in SEVERITIES)
            require(item["confidence"] in ("LOW", "MEDIUM", "HIGH"))
            require(date.fromisoformat(item["due"]).isoformat() == item["due"])
        else:
            require(not any(item[x] != "" for x in ("severity", "confidence", "due")))
    inventory = review["inventory"]
    require(isinstance(inventory, list))
    for item in inventory:
        require(set(item) == {"category", "source", "purpose", "storage", "access",
                              "retention", "recipient", "deletion", "owner"})
        require(all(identifier(v) for v in item.values()))
    require(controls["C17"]["state"] != "PASS" or inventory)
    states = [c["state"] for c in controls.values()]
    label, code = status(result)
    if code in (2, 3):
        return label, code
    if "PENDING" in states or any(controls[k]["state"] == "NA"
                                  for k in ("C04", "C13", "C30")):
        return "INCOMPLETE", 2
    if code or "FAIL" in states:
        return "FINDINGS", 1
    return "APPROVED", 0
