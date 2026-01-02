import json
from typing import Any, Dict, List, Tuple, Union

from validator import validate


Report = Dict[str, Any]


def load_transactions_from_json(path: str) -> List[dict]:
    """
    Supports:
      A) [ {...}, {...} ]
      B) {"transactions": [ {...}, {...} ]}
    """
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, list):
        return data

    if isinstance(data, dict) and isinstance(data.get("transactions"), list):
        return data["transactions"]

    raise ValueError("Invalid input JSON format. Expected a list or {'transactions': [...]}.")


def _meta_for(code: str, config: dict) -> dict:
    meta = config["ERRORS"].get(code)
    if meta is None:
        return {
            "message": "Unknown error code",
            "severity": "P2",
            "owner": "Unknown",
            "layer": "unknown",
            "test_type": "REGRESSION",
        }
    return meta


def _bump_by_reason(summary: dict, code: str) -> None:
    summary["by_reason"][code] = summary["by_reason"].get(code, 0) + 1


def _normalize_valid_fields(tx: dict) -> dict:
    """
    Runs ONLY on valid rows.
    If this fails, validator rules are incomplete.
    """
    cleaned = dict(tx)
    cleaned["id"] = int(str(cleaned.get("id")).strip())
    cleaned["amount"] = float(str(cleaned.get("amount")).strip())
    cleaned["currency"] = str(cleaned.get("currency")).lower().strip()
    cleaned["status"] = str(cleaned.get("status")).lower().strip()
    cleaned["device"] = str(cleaned.get("device")).lower().strip()
    return cleaned


def build_report(transactions: List[dict], config: dict) -> Report:
    report: Report = {
        "summary": {
            "total": 0,
            "valid": 0,
            "invalid": 0,
            "by_reason": {},
        },
        "valid": [],
        "invalid": [],
    }

    for tx in transactions:
        report["summary"]["total"] += 1

        result = validate(tx, config)

        if isinstance(result, str):
            code = result
            meta = _meta_for(code, config)

            report["summary"]["invalid"] += 1
            _bump_by_reason(report["summary"], code)

            report["invalid"].append({
                "id": tx.get("id"),
                "reason_code": code,
                "message": meta["message"],
                "severity": meta["severity"],
                "owner": meta["owner"],
                "layer": meta["layer"],
                "test_type": meta["test_type"],
                "details": {},
                "raw": dict(tx),
                "normalized": None,
            })
            continue

        normalized, err = result

        if err is None:
            report["summary"]["valid"] += 1
            report["valid"].append(_normalize_valid_fields(normalized))
        else:
            code = err
            meta = _meta_for(code, config)

            report["summary"]["invalid"] += 1
            _bump_by_reason(report["summary"], code)

            report["invalid"].append({
                "id": (normalized.get("id") if isinstance(normalized, dict) else tx.get("id")),
                "reason_code": code,
                "message": meta["message"],
                "severity": meta["severity"],
                "owner": meta["owner"],
                "layer": meta["layer"],
                "test_type": meta["test_type"],
                "details": {},
                "raw": dict(tx),
                "normalized": (dict(normalized) if isinstance(normalized, dict) else None),
            })

    return report


def report_gate(report: Report, p1_threshold: int = 15) -> dict:
    """
    Gate policy:
      - any P0 => FAIL
      - P1 count > threshold => FAIL
      - else PASS
    """
    p0 = 0
    p1 = 0

    for row in report["invalid"]:
        sev = str(row.get("severity", "")).lower().strip()
        if sev == "p0":
            p0 += 1
        elif sev == "p1":
            p1 += 1

    gate = {
        "ci_status": "PASS",
        "exit_code": 0,
        "fail_reason": {"severity": None, "count": 0},
        "counts": {"p0": p0, "p1": p1},
    }

    if p0 >= 1:
        gate["ci_status"] = "FAIL"
        gate["exit_code"] = 1
        gate["fail_reason"] = {"severity": "P0", "count": p0}
    elif p1 > p1_threshold:
        gate["ci_status"] = "FAIL"
        gate["exit_code"] = 1
        gate["fail_reason"] = {"severity": "P1", "count": p1}

    return gate


def make_ci_payload(report: Report, gate: dict, top_n: int = 3, source_file: str = "") -> dict:
    by_reason = report["summary"]["by_reason"]
    top_errors = [
        {"code": code, "count": count}
        for code, count in sorted(by_reason.items(), key=lambda x: x[1], reverse=True)[:top_n]
    ]

    payload = {
        "source": {"file": source_file},
        "ci": {
            "status": gate["ci_status"],
            "exit_code": gate["exit_code"],
            "fail_reason": gate["fail_reason"],
            "counts": gate.get("counts", {}),
        },
        "summary": {
            "total": report["summary"]["total"],
            "valid": report["summary"]["valid"],
            "invalid": report["summary"]["invalid"],
            "by_reason": report["summary"]["by_reason"],
        },
        "top_errors": top_errors,
    }

    return payload


def save_json(payload: dict, path: str = "ci_report.json") -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

