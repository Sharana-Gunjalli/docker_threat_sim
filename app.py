from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Log Collector")

OUT = Path("outputs")
OUT.mkdir(parents=True, exist_ok=True)
LOG_PATH = OUT / "collector_logs.jsonl"

class LogEvent(BaseModel):
    event_type: Literal["auth_fail", "port_scan", "dns_exfil_sim", "crypto_miner_sim"]
    src_ip: str
    host: str
    message: str

@app.post("/ingest")
def ingest(event: LogEvent):
    row = event.model_dump()
    row["ingested_at"] = datetime.now(timezone.utc).isoformat()
    LOG_PATH.write_text(LOG_PATH.read_text(encoding="utf-8") + "", encoding="utf-8") if LOG_PATH.exists() else None
    with LOG_PATH.open("a", encoding="utf-8") as f:
        import json
        f.write(json.dumps(row) + "\n")
    return {"status": "ok"}
