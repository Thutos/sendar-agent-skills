# Experimental ChatGPT 1.1.4-preview.1 — published Agent Plugins 1.1.0

Prepared by Sendar; no OpenAI affiliation or approval implied. Reuses the exact prior skills, OAuth payload/scopes, icon and five positive/three negative case definitions. Only schema identifiers, package version and README changed. Previous frozen candidates remain intact.

The official spec release v1.1.0 was tagged 2026-12-16 at commit 3d00b03add3144cf21697ece5b233cb2af41d886. Per-server extensions were added by https://github.com/agentplugins/agent-plugins-spec/pull/85 and published by https://github.com/agentplugins/agent-plugins-spec/pull/109. Snapshotted schemas are from that release. Both schema identifiers now match 1.1.0.

This resolves the offline declared-schema conflict without stripping required auth metadata. OpenAI packaging examples still cite 1.0.0: https://developers.openai.com/plugins/build/plugins . Acceptance of 1.1.0 by the OpenAI portal and actual clients is UNVERIFIED. Do not replace an approved or submitted package on this evidence.

Official intake remains the existing Sendar draft asdk_app_6abcbdf396348191a05fd8f2753a4afb at https://platform.openai.com/plugins . No new listing or maintainer issue is needed: upstream already resolved the schema contract. Existing owner verification, authorized synthetic host acceptance, secure reviewer access and actual walkthrough prerequisites remain. No new grants, terms, costs or customer sends.

Run verify.py, unittest discovery and schema-audit/check.py with jsonschema==4.25.1. Local checks establish structural validity and unchanged payload only, not host/portal approval. ChatGPT and Codex host evidence must remain separate.

## Canonical schema deployment verified — 18 December 2026
Both canonical 1.1.0 schema URLs returned HTTP 200 and byte-match the frozen v1.1.0 snapshots. See schema-audit/deployment-2026-12-18.json for dated URL, byte size and SHA-256 evidence. The earlier deployment blocker is resolved. Offline validation passes without removing OAuth extensions.

This is specification-site deployment evidence, NOT OpenAI parser/portal acceptance, host testing, review approval or public listing. Existing ownership verification, authorized synthetic host context, secure reviewer access and walkthrough prerequisites remain. Preserve prior candidates and use the existing OpenAI draft only. The separate Codex compatibility candidate uses .codex-plugin and HTTP config; do not apply portable-schema changes to it blindly.
