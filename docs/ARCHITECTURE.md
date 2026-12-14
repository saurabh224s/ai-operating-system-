# Architecture

## Current foundation

AOS is organized around narrow interfaces so integrations can be added without coupling the core to a single vendor.

- **Agent** coordinates a task, runner, optional tools, and optional memory.
- **Runner** is a provider adapter contract. `LocalRunner` is deterministic and offline; it is not a language model.
- **ToolRegistry** stores explicit tool definitions and requires an allow-list at invocation time.
- **MemoryStore** persists scoped records in SQLite. Current retrieval is keyword matching, not embeddings or semantic search.
- **Skills** are Markdown instruction packs discovered from a local directory. Skill text is untrusted input and must be reviewed before use.
- **run_pipeline** provides sequential orchestration with explicit step order and fail-fast behavior.

## Intended extension points

1. Model adapters: OpenAI-compatible APIs, Anthropic, Gemini, local inference.
2. MCP adapter: connect to explicitly configured MCP servers and expose reviewed tools.
3. Retrieval: embedding interface plus vector and graph backends; retain source provenance.
4. Orchestration: branching, checkpoints, retries, budgets, cancellation, and human approval.
5. Browser and code execution: isolated execution environments with scoped credentials.
6. Observability: structured events, traces, redaction, and evaluation datasets.

## Trust boundaries

User input, model output, skill files, retrieved documents, tool results, and external services are separate trust domains. Retrieved text must never be allowed to silently expand tool permissions. Tool access is granted by application configuration, not by model-generated text.

## Non-goals of v0.1

The starter does not provide autonomous shell access, production multi-agent coordination, semantic RAG, a hosted control plane, or built-in commercial model integrations.
