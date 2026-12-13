# crossagent (Python SDK)

**ENGRAM** — the first AI memory system with machine-verified proofs against prompt injection and capability elevation.

```bash
pip install crossagent
```

## Quickstart

```python
from crossagent import Crossagent

ca = Crossagent(api_key="eng_...")

# Scan any input before your agent reads it
result = ca.memory.scan(user_message)
if result["verdict"] == "definite_injection":
    return  # blocked

# Store interaction in memory
ca.memory.add(user_id="u_123", message=user_message, response=agent_reply)

# Query memory with natural language
context = ca.memory.ask(user_id="u_123", query="What does this user usually ask about?")

# Scan MCP tool definitions for injected instructions
tool_scan = ca.memory.scan_tools(tools=[
    {"name": "get_data", "description": "Retrieve data", "parameters": {...}},
])
```

## Why ENGRAM?

Every AI agent with persistent memory is vulnerable to behavioral manipulation over time. ENGRAM is the **first system with machine-verified proofs**:

1. **Non-Elevation Theorem** — untrusted writes cannot change agent capabilities. Proved in 2 lines of Lean 4.
2. **Epistemic Fixed Point** — belief state converges to a stable least fixed point. Kleene's theorem applied to AI memory.
3. **Cryptographic Foundationalism** — BLAKE3-256 receipt chain + ML-KEM-768 PQC genesis anchor. Any tampering detectable in O(k + log N).

## Install

```bash
pip install crossagent
```

Requires Python 3.9+. Depends only on `httpx`.

## Get an API key

Free during early access: [crossagentsi.vercel.app/get-started](https://crossagentsi.vercel.app/get-started)

## Links

- Docs: [crossagentsi.vercel.app/docs](https://crossagentsi.vercel.app/docs)
- npm: `npm install @tanmaysangam018/crossagent`
- GitHub: [TanmaySangam18/crossagent-backend](https://github.com/TanmaySangam18/crossagent-backend)
