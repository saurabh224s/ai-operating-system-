# AI Operating System (AOS)

**An open, modular foundation for building reliable AI-agent systems.**

AOS brings together the patterns explored across this project's research: skills, tools, memory, orchestration, research workflows, security boundaries, and evaluation. The first release is deliberately small, local-first, dependency-light, and testable.

> Status: **early foundation / v0.1.0**. This is a working starter architecture, not a claim that every integration or capability is complete.

## What is here

- **Agent runtime:** provider-neutral interface and deterministic local runner.
- **Skills:** discoverable Markdown skill packs with metadata and safe loading.
- **Tools:** explicit registration, JSON-schema-like input validation, and allow-listed execution.
- **Memory:** local SQLite store with scoped records, timestamps, metadata, and keyword retrieval.
- **Orchestration:** sequential task pipeline with structured results and failure propagation.
- **Safety:** tool allow-listing, input validation, no implicit shell execution, and secret-handling guidance.
- **Evaluation:** unit tests and a simple repeatable smoke test.
- **Extensibility:** adapter seams for model providers, MCP clients, vector/graph stores, browser automation, and observability.

## Quick start

Requires Python 3.11+.

```bash
git clone https://github.com/saurabh224s/ai-operating-system-.git
cd ai-operating-system-
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
aos --help
aos demo
pytest
```

No API key or external service is needed for the demo. The default runner is intentionally deterministic and offline.

## Example: use the Python API

```python
from aos import Agent, LocalRunner, MemoryStore, ToolRegistry

memory = MemoryStore(":memory:")
tools = ToolRegistry()
agent = Agent(name="starter-agent", runner=LocalRunner(), tools=tools, memory=memory)

result = agent.run("Summarize the purpose of this project")
print(result.output)
```

## Repository map

| Path | Purpose |
|---|---|
| `src/aos/` | Runtime, tools, skills, memory, orchestration, CLI |
| `skills/` | Example skill packs |
| `docs/` | Architecture, security, roadmap, integration guidance |
| `tests/` | Automated tests |
| `.github/workflows/` | CI |

## Design principles

1. **Local-first:** useful development and tests work without network access.
2. **Provider-neutral:** model vendors are adapters, not the architecture.
3. **Explicit capabilities:** tools are registered and allow-listed; no implicit command execution.
4. **Inspectable state:** memory is stored locally and can be queried or deleted.
5. **Small core:** integrations remain optional modules.
6. **Human control:** external side effects require explicit application-level approval.
7. **Evidence over claims:** a feature is complete only when documented and tested.

## Roadmap

See [docs/ROADMAP.md](docs/ROADMAP.md). Planned integration tracks include MCP, provider adapters, retrieval backends, browser automation, multi-agent delegation, tracing, and red-team evaluation. They are not represented as implemented in this starter.

## Security

Read [SECURITY.md](SECURITY.md) before connecting tools or model providers. Never commit API keys, personal data, or production credentials. Treat retrieved content and skill files as untrusted input.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Issues and pull requests are welcome; keep changes focused and add tests.

## License

MIT. See [LICENSE](LICENSE).
