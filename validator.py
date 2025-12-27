from __future__ import annotations

import json
from pathlib import Path
from collections import Counter

LOG_PATH = Path("../../outputs/docker_threat_sim/collector_logs.jsonl")

def main() -> None:
    if not LOG_PATH.exists():
        print("❌ No logs found. Run `docker compose up --build` first.")
        return

    counts = Counter()
    with LOG_PATH.open("r", encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            counts[row["event_type"]] += 1

    print("✅ Observed events:")
    for k, v in counts.most_common():
        print(f"- {k}: {v}")

    expected = {"auth_fail", "port_scan", "dns_exfil_sim", "crypto_miner_sim"}
    missing = expected - set(counts.keys())
    if missing:
        print(f"⚠️ Missing expected event types: {sorted(missing)}")
    else:
        print("✅ All expected event types present.")

if __name__ == "__main__":
    main()
