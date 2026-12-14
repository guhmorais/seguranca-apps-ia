"""Relatórios privados, gerados exclusivamente de campos selecionados."""
import csv
import html
import io
import json
import os
import zipfile
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from reportlab.pdfgen.canvas import Canvas

from policy import CONTROLS, canonical, require, SEVERITIES


def cipher(password, salt):
    require(len(password) >= 16)
    key = Scrypt(salt=salt, length=32, n=131072, r=8, p=1).derive(password.encode())
    return AESGCM(key)


def seal(data, password, expiration):
    salt, nonce = os.urandom(16), os.urandom(12)
    header = b"SIA2" + expiration.to_bytes(8, "big") + salt + nonce
    return header + cipher(password, salt).encrypt(nonce, data, header)


def unseal(raw, password, expired=False):
    require(raw[:4] == b"SIA2" and len(raw) >= 56)
    data = cipher(password, raw[12:28]).decrypt(raw[28:40], raw[40:], raw[:40])
    require(expired == (int.from_bytes(raw[4:12], "big") <= datetime.now(timezone.utc).timestamp()))
    return data


def private_folder(folder):
    require(not folder.is_symlink() and not folder.exists())
    folder.mkdir(mode=0o700)
    return folder


def write_new(path, data):
    with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL |
                           os.O_NOFOLLOW, 0o600), "wb") as out:
        out.write(data)


def table(rows):
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerows(rows)
    return out.getvalue()


def summarize(scope, result, review, label, previous=None):
    now = datetime.now(timezone.utc)
    records = review["controls"]
    if previous:
        require(previous["project"] == scope["project"])
        require(previous["time"] < now.isoformat())
    changes = {}
    resolved_hours = []
    for key, ctl in records.items():
        before = previous["controls"][key] if previous else {}
        old, new = before.get("state"), ctl["state"]
        ever = before.get("ever_failed", False)
        if new == "FAIL":
            change = "aberto" if old == "FAIL" else "reaberto" if ever else "novo"
        elif old == "FAIL" and new == "PASS":
            change = "corrigido"
        else:
            change = "pendente" if new == "PENDING" else "sem transição confirmada"
        opened = before.get("opened")
        if new == "FAIL" and not opened:
            opened = now.isoformat()
        if new == "PASS" and opened:
            elapsed = now - datetime.fromisoformat(opened)
            resolved_hours.append(elapsed.total_seconds()/3600)
            opened = None
        changes[key] = dict(ctl, transition=change, ever_failed=ever or new == "FAIL",
                            opened=opened)
    count = Counter(c["state"] for c in records.values())
    applicable = len(records) - count["NA"]
    coverage = round(100 * (count["PASS"] + count["FAIL"]) / applicable, 1) if applicable else 0
    return dict(version="2.0", project=scope["project"], ticket=scope["ticket"],
                approver=scope["approver"], time=now.isoformat(), verdict=label,
                expires=int((now + timedelta(days=scope["days"])).timestamp()),
                counts=dict(count), coverage=coverage, controls=changes,
                severity=dict(Counter(c["severity"] for c in records.values() if c["state"] == "FAIL")),
                previous_time=previous["time"] if previous else None,
                reopened=sum(c["transition"] == "reaberto" for c in changes.values()),
                mttr_hours=round(sum(resolved_hours)/len(resolved_hours), 2) if resolved_hours else None,
                inventory=review["inventory"], scan=result)


def bundle(summary):
    out = io.BytesIO()
    scan = summary["scan"]
    lines = ["Segurança Apps IA | Revisão local (modo formal)", summary["project"] + " / " + summary["verdict"],
             summary["time"], "Cobertura dos controles aplicáveis: %s%%" % summary["coverage"],
             "Lidos: %d | Omitidos: %d | Diretórios excluídos: %d" %
             (scan["read"], scan["skipped"], scan["excluded_dirs"]),
             "Candidatos locais: %d" % len(scan["alerts"]),
             "Escopo limitado à árvore lida. Histórico Git e serviços externos não avaliados."]
    lines += ["Reabertos: %d | Tempo médio até confirmação da correção (h): %s" %
              (summary["reopened"], summary["mttr_hours"] if summary["mttr_hours"] is not None else "sem dados"),
              "Pendentes: %d | Inaplicáveis: %d" %
              (summary["counts"].get("PENDING", 0), summary["counts"].get("NA", 0))]
    rows = [["ID", "Controle", "Estado", "Gravidade", "Confiança", "Responsável",
             "Prazo", "Evidência", "Evolução"]]
    results = []
    def priority(pair):
        level = pair[1]["severity"]
        return -(SEVERITIES.index(level) + 1) if level else 0
    for key, item in sorted(summary["controls"].items(), key=priority):
        title = CONTROLS[key]["titulo"]
        rows.append([key, title] + [item[k] for k in ("state", "severity", "confidence",
                                                     "owner", "due", "ref", "transition")])
        if item["state"] == "FAIL":
            results.append(dict(ruleId=key, level="error", message=dict(text=title)))
            lines.append(key + " " + title + " / " + item["severity"] + " / " + item["due"])
    for alert in scan["alerts"]:
        results.append(dict(ruleId=alert["rule"], level="warning", message=dict(text=alert["kind"]),
                            locations=[{"physicalLocation": {
                                "artifactLocation": {"uri": quote(alert["path"])},
                                "region": {"startLine": alert["line"]}}}]))
    sarif = {"version": "2.1.0", "runs": [{"tool": {"driver": {"name": "seguranca-apps-ia"}},
                                          "results": results}]}
    pdf = io.BytesIO()
    page = Canvas(pdf, pagesize=(595, 842))
    y = 790
    for i, line in enumerate(lines):
        if y < 50:
            page.showPage()
            y = 790
        page.setFont("Helvetica-Bold" if i < 2 else "Helvetica", 14 if i < 2 else 10)
        page.drawString(35, y, line[:110])
        y -= 19
    page.save()
    dashboard = """<!doctype html><html lang=pt-BR><meta charset=utf-8>
    <meta name=viewport content="width=device-width, initial-scale=1">
    <meta http-equiv=Content-Security-Policy content="default-src 'none'; style-src 'unsafe-inline'">
    <title>Auditoria local</title><style>body{font:16px system-ui;color:#163550;margin:4%}
    table{border-collapse:collapse;width:100%}td,th{text-align:left;padding:10px;border-bottom:1px solid #ccd}
    th{background:#163550;color:white}tr.FAIL{background:#fee}tr.PENDING{background:#fff3dc}
    progress{accent-color:#007763;width:100%}div{overflow:auto}</style>"""
    dashboard += "<h1>" + html.escape(lines[1]) + "</h1><progress max=100 value=%s></progress>" % summary["coverage"]
    dashboard += "".join("<p>"+html.escape(x)+"</p>" for x in lines[2:9])
    dashboard += "<p>" + html.escape(" · ".join(f"{k}: {v}" for k,v in summary["severity"].items())) + "</p>"
    dashboard += "<div><table>"
    for i, row in enumerate(rows):
        tag = "td" if i else "th"
        dashboard += '<tr class="%s">' % row[2] + "".join(
            f"<{tag}>{html.escape(cell)}</{tag}>" for cell in row) + "</tr>"
    dashboard += "</table></div></html>"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("auditoria.json", canonical(summary))
        z.writestr("controles.csv", table(rows))
        z.writestr("executivo.pdf", pdf.getvalue())
        z.writestr("painel.html", dashboard)
        z.writestr("resultado.sarif", canonical(sarif))
        z.writestr("tecnico.md", "# " + "\n\n".join(lines) + "\n\n" +
                   "\n".join("- " + " · ".join(row) for row in rows[1:]))
    return out.getvalue()


def read_previous(data):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        return json.loads(z.read("auditoria.json"))
