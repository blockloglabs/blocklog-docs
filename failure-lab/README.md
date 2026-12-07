# Agent failure lab

Run with Python 3.10+ and no dependencies:

```bash
python -m unittest discover -s failure-lab -p 'test_*.py' -v
```

The examples demonstrate duplicate side effects after retry and a process-local idempotency guard. No external APIs, credentials or Blocklog account required.

The guard is deliberately educational: it is not durable, concurrent or suitable for real payments or other consequential actions. Production systems need durable atomic state and downstream idempotency or reconciliation.

See the [readiness checklist](../production-agent-readiness.md).
