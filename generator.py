from __future__ import annotations

import os
import random
import time
import requests

COLLECTOR_URL = os.getenv("COLLECTOR_URL", "http://localhost:8000/ingest")

EVENTS = [
    ("auth_fail", "Failed login attempt (synthetic)"),
    ("port_scan", "Port scan pattern observed (synthetic)"),
    ("dns_exfil_sim", "DNS exfiltration-like burst (synthetic)"),
    ("crypto_miner_sim", "Crypto miner indicator (synthetic)"),
]

def rand_ip() -> str:
    return f"{random.randint(1,255)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(0,255)}"

def main():
    random.seed(3)
    host = "demo-host-1"
    for _ in range(40):
        et, msg = random.choice(EVENTS)
        payload = {
            "event_type": et,
            "src_ip": rand_ip(),
            "host": host,
            "message": msg,
        }
        try:
            requests.post(COLLECTOR_URL, json=payload, timeout=2)
        except Exception:
            pass
        time.sleep(0.2)

if __name__ == "__main__":
    main()
