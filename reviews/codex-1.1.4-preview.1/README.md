# Codex 1.1.4-preview.1 — experimental review

Prepared by Sendar, not affiliated with OpenAI. Corrects missing required OAuth submission metadata in the existing compatibility candidate. No replacement of previous candidates or root releases. No new scopes or grants.

Run `python3 verify.py` and `python3 -m unittest discover -v` from this directory. Frozen ZIP SHA256: `1e2d4070aa7665d282e2d5716cd6a900012f96fafea401013291e0f86d66c94e`.

Official intake: https://platform.openai.com/plugins — use existing Sendar identity/draft, never a duplicate. This Sendar-owned PR is not official intake. Existing ownership verification, authorized synthetic OAuth/tool tests, secure reviewer access and accessible walkthrough remain required. Installation/discovery alone is not full host acceptance; review approval and public listing remain separate.

Sources checked 2026-12-26: https://developers.openai.com/plugins/build/plugins and https://developers.openai.com/plugins/deploy/submission . OAuth URLs are read from https://sendar.app/.well-known/oauth-authorization-server; frozen public response retained.

## Actual isolated host evidence — 26 December 2026
Codex CLI 0.171.0-alpha.13.2: installation, all ten installed byte hashes, four enabled skills, onboarding skill and declared MCP sendar PASS. See host-parser-2026-12-26.json. No remote MCP startup, authentication, tools or model execution. This does not establish full host or portal acceptance.
