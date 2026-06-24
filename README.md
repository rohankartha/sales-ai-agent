# Self-Improving Call Center Agent Starter

This starter demonstrates a simple self-improving outbound sales agent with:

- a mock voice call flow,
- memory of prior conversations,
- outcome analysis,
- script optimization rules,
- and a demo that runs at least 2 learning iterations.

## What it includes

- `src/main.py`: CLI entrypoint that runs the demo
- `src/data/customer_profiles.py`: sample customers used for simulation
- `src/engine/call_simulator.py`: mock voice conversation engine
- `src/engine/improvement_engine.py`: learns from objections and outcomes
- `src/engine/script_manager.py`: stores the evolving script and rules
- `src/models.py`: shared data models

## Quick start

```bash
python3 src/main.py
```

## How the improvement loop works

1. The agent starts with a baseline sales script.
2. Simulated customers raise objections such as price or lack of time.
3. Each call is scored as `won`, `follow_up`, or `lost`.
4. The improvement engine aggregates objection outcomes.
5. If an objection repeatedly performs poorly, the script manager adds or updates a rule:
   - "When objection X occurs, try response Y"
6. The next iteration uses the updated script.

## How to extend this for the reference stack

### LLM

Replace the mock response selection in `src/engine/call_simulator.py` with a live model call to Gemini, Claude, OpenAI, or an open-source model.

### Voice

Replace the mock TTS/STT logs with:

- Wispr Flow,
- ElevenLabs,
- or any telephony + STT/TTS provider.

### Workflow orchestration

Use n8n or Dify to orchestrate:

- lead intake,
- call scheduling,
- transcript storage,
- post-call analysis,
- and script update approval.

### Persistence

Right now memory is in-process. For a fuller demo, persist:

- transcripts,
- objection statistics,
- script versions,
- and lead outcomes

to a database such as Postgres or SQLite.
