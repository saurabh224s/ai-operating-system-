# Security Policy

## Supported status

This project is an early-stage starter. Do not deploy it with sensitive data or production credentials without an independent security review.

## Reporting a vulnerability

Please do not publish exploit details in a public issue. Contact the repository owner privately through GitHub's security advisory feature if enabled; otherwise request a private reporting channel.

## Safe-use rules

- Never commit API keys, tokens, cookies, private keys, or personal data.
- Treat prompts, skills, retrieved pages, files, and tool outputs as untrusted.
- Keep tools disabled unless explicitly registered and allow-listed.
- Do not add arbitrary shell execution as a default tool.
- Run untrusted code in an isolated, resource-limited sandbox.
- Use least-privilege credentials and rotate any exposed secret immediately.
- Require human approval for payments, deletion, publication, deployment, or other consequential side effects.
- Log decisions and tool calls while redacting secrets and sensitive content.
- Pin dependencies and review updates before production use.

## Scope note

The current core does not execute shell commands or contact external model providers. The SQLite memory store is local plaintext; protect the database file appropriately.
