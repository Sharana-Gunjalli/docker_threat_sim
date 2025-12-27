# Dockerized Threat Simulation Framework (Local)

A minimal, safe demo inspired by containerized threat simulations:
- Brings up a "generator" container that emits benign synthetic security logs
- A "collector" service (FastAPI) receives logs and stores them locally
- A small "validator" script checks whether expected patterns were observed

## Run
```bash
cd projects/docker_threat_sim
docker compose up --build
```

Then in another terminal:
```bash
python validator.py
```

## Why this matters
This shows the same engineering pattern used with real security tooling:
- repeatable simulation
- central log collection
- automated validation of detection coverage

No real malware or exploitation is included.
