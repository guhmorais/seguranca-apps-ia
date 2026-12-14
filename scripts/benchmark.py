"""Mede respostas em lote sem chamar nenhum modelo."""
import json
from pathlib import Path
import sys
from math import isfinite


def measure(truth, predictions):
    ids = set(truth)
    def assert_bool(value):
        return type(value) is bool
    if not ids or not predictions or not all(map(assert_bool, truth.values())):
        raise ValueError
    tp = fp = fn = tn = missing = 0
    cost = seconds = supported = 0
    for run in predictions:
        answers = run["answers"]
        if set(answers) - ids or not all(map(assert_bool, answers.values())):
            raise ValueError
        if not all(isfinite(run[k]) and run[k] >= 0 for k in ("cost", "seconds")):
            raise ValueError
        refs = run.get("verified_refs", [])
        if not isinstance(refs,list) or not set(refs) <= set(answers):
            raise ValueError
        supported += len(set(refs))
        cost += run["cost"]
        seconds += run["seconds"]
        for key, expected in truth.items():
            missing += key not in answers
            if expected:
                tp += answers.get(key) is True
                fn += answers.get(key) is not True
            elif key in answers:
                fp += answers[key]
                tn += not answers[key]
    def ratio(a, b):
        return round(a / b, 4) if b else None
    stable = sum(len({r["answers"].get(k) for r in predictions}) == 1
                 and k in predictions[0]["answers"] for k in ids)
    return dict(tp=tp, fp=fp, tn=tn, fn=fn, missing=missing,
                precision=ratio(tp, tp+fp), recall=ratio(tp, tp+fn),
                coverage=1-missing/(len(ids)*len(predictions)),
                consistency=ratio(stable, len(ids)) if len(predictions) > 1 else None,
                evidence_rate=ratio(supported, len(ids)*len(predictions)-missing),
                cost=cost, seconds=seconds)


if __name__ == "__main__":
    truth = json.loads((Path(__file__).resolve().parents[1]/"benchmark/gabarito.json").read_text())
    print(json.dumps(measure(truth, json.loads(Path(sys.argv[1]).read_text()))))
