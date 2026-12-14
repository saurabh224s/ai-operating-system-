# Roadmap

## v0.1 — foundation (current)
- [x] Provider-neutral runner contract and offline demo
- [x] Explicit tool registry and allow-list enforcement
- [x] SQLite scoped memory with keyword search and deletion
- [x] Markdown skill discovery
- [x] Sequential pipeline primitive
- [x] Unit tests and CI workflow

## v0.2 — useful integrations
- [ ] Provider adapters with timeout, retry, budget, and redaction policies
- [ ] MCP client adapter with server allow-list and per-tool approval
- [ ] JSON Schema validation for tool inputs
- [ ] Structured run events and trace export
- [ ] Config file with strict schema and safe defaults

## v0.3 — knowledge and orchestration
- [ ] Embedding interface and pluggable vector stores
- [ ] Document ingestion with provenance and chunk citations
- [ ] Graph memory adapter
- [ ] Workflow branching, checkpoint/resume, cancellation
- [ ] Human approval gates for side-effecting actions

## v0.4 — evaluation and security
- [ ] Task-evaluation harness and golden datasets
- [ ] Prompt-injection and tool-abuse red-team suite
- [ ] Policy tests for permission boundaries
- [ ] Cost, latency, and reliability metrics
- [ ] Dependency and secret scanning

## v1.0 — production readiness gate
- [ ] Threat model and security review
- [ ] Stable public APIs and migration policy
- [ ] Integration test matrix
- [ ] Operational docs, backups, observability, and recovery
- [ ] Reproducible release process

Roadmap items are proposals, not implemented features. Completion requires code, tests, documentation, and review.
