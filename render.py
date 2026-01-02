from typing import Any, Dict, List


def render_mode(mode: str, report: dict, gate: dict) -> str:
    mode = (mode or "").strip().lower()

    if mode == "summary":
        return render_summary(report)
    if mode == "invalid_summary":
        return render_invalid_summary(report)
    if mode == "debug_view":
        return render_debug_view(report)
    if mode == "ci":
        return render_ci_view(report, gate)
    if mode == "gate":
        return render_gate_view(gate)

    return "Unknown mode"


def render_summary(report: dict) -> str:
    summary = report.get("summary", {})
    by_reason = summary.get("by_reason", {})

    lines = []
    lines.append("SUMMARY")
    lines.append("-" * 40)
    lines.append(f"Total:   {summary.get('total', 0)}")
    lines.append(f"Valid:   {summary.get('valid', 0)}")
    lines.append(f"Invalid: {summary.get('invalid', 0)}")
    lines.append("")
    lines.append("ERRORS BY REASON")
    lines.append("-" * 40)

    if not by_reason:
        lines.append("No errors")
        return "\n".join(lines)

    for code, count in sorted(by_reason.items(), key=lambda x: x[1], reverse=True):
        lines.append(f"- {code}: {count}")

    return "\n".join(lines)


def render_invalid_summary(report: dict) -> str:
    inv = report.get("invalid", [])
    if not inv:
        return "INVALID SUMMARY\n" + "-" * 40 + "\nNo invalid rows"

    header = "ID | REASON_CODE | SEVERITY | OWNER | LAYER | TEST_TYPE"
    sep = "-" * 110

    lines = []
    lines.append("INVALID SUMMARY")
    lines.append(sep)
    lines.append(header)
    lines.append(sep)

    for row in inv:
        lines.append(
            f"{row.get('id')} | {row.get('reason_code')} | {row.get('severity')} | "
            f"{row.get('owner')} | {row.get('layer')} | {row.get('test_type')}"
        )

    return "\n".join(lines)


def render_debug_view(report: dict) -> str:
    inv = report.get("invalid", [])
    if not inv:
        return "DEBUG VIEW\n" + "-" * 40 + "\nNo invalid rows"

    sep = "-" * 70
    lines = []
    lines.append("DEBUG VIEW (invalid rows)")
    lines.append(sep)

    for row in inv:
        lines.append(f"ID: {row.get('id')}")
        lines.append(f"Code: {row.get('reason_code')}")
        lines.append(f"Message: {row.get('message')}")
        lines.append(f"Severity: {row.get('severity')} | Owner: {row.get('owner')} | Layer: {row.get('layer')} | Test: {row.get('test_type')}")
        lines.append(f"Details: {row.get('details')}")
        lines.append(f"Normalized: {row.get('normalized')}")
        lines.append(f"Raw: {row.get('raw')}")
        lines.append(sep)

    return "\n".join(lines)


def render_ci_view(report: dict, gate: dict) -> str:
    summary = report.get("summary", {})
    by_reason = summary.get("by_reason", {})

    lines = []
    lines.append("CI VIEW")
    lines.append("-" * 40)
    lines.append(f"CI Status: {gate.get('ci_status')}")
    lines.append(f"Exit Code: {gate.get('exit_code')}")
    lines.append(f"Total: {summary.get('total', 0)} | Valid: {summary.get('valid', 0)} | Invalid: {summary.get('invalid', 0)}")
    lines.append("")
    lines.append("TOP 3 ERRORS")
    lines.append("-" * 40)

    top3 = sorted(by_reason.items(), key=lambda x: x[1], reverse=True)[:3]
    if not top3:
        lines.append("None")
    else:
        for code, count in top3:
            lines.append(f"- {code}: {count}")

    return "\n".join(lines)


def render_gate_view(gate: dict) -> str:
    fr = gate.get("fail_reason", {})
    counts = gate.get("counts", {})

    lines = []
    lines.append("GATE")
    lines.append("-" * 40)
    lines.append(f"CI Status: {gate.get('ci_status')}")
    lines.append(f"Exit Code: {gate.get('exit_code')}")
    lines.append(f"Fail Reason: {fr}")
    lines.append(f"Counts: {counts}")
    return "\n".join(lines)