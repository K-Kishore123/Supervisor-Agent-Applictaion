# Supervisor Agent Application

A lightweight multi-agent workflow demonstrating a supervisor that decomposes a request, delegates work to specialist agents, and combines their outputs. The baseline is deterministic and runs without external services or API keys. It is an orchestration demo, not an autonomous production agent.

## Run
```bash
pip install -r requirements.txt
python -m src.main --task "Research the benefits and risks of renewable energy"
```

## Architecture
- Supervisor: selects tasks and delegates.
- Research agent: produces a structured research checklist.
- Analyst agent: organizes considerations and risks.
- Writer agent: composes a concise report.
- Each agent returns traceable text; replace demo agents with verified tools only after adding authentication, logging, approval gates and evaluation.
