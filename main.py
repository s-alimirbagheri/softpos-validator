import sys
from conf import get_config
from report import (
    load_transactions_from_json,
    build_report,
    report_gate,
    make_ci_payload,
    save_json,
)
from render import render_mode


def main():
    config = get_config()

    input_path = sys.argv[1] if len(sys.argv) > 1 else "transactions.json"

    transactions = load_transactions_from_json(input_path)

    report = build_report(transactions, config)
    gate = report_gate(report, p1_threshold=15)

    
    modes = ["summary", "invalid_summary", "debug_view", "ci", "gate"]

    for m in modes:
        print(render_mode(m, report, gate))
        print() 

    payload = make_ci_payload(report, gate, top_n=3, source_file=input_path)
    save_json(payload, "ci_report.json")
    print("Saved: ci_report.json")

    sys.exit(gate["exit_code"])


if __name__ == "__main__":
    main()