# Experimental ChatGPT 1.1.4-preview.1 — published Agent Plugins 1.1.0

Prepared by Sendar; no OpenAI affiliation or approval implied. Reuses the exact prior skills, OAuth payload/scopes, icon and five positive/three negative case definitions. Only schema identifiers, package version and README changed. Previous frozen candidates remain intact.

The official spec release v1.1.0 was tagged 2026-12-16 at commit 3d00b03add3144cf21697ece5b233cb2af41d886. Per-server extensions were added by https://github.com/agentplugins/agent-plugins-spec/pull/85 and published by https://github.com/agentplugins/agent-plugins-spec/pull/109. Snapshotted schemas are from that release. Both schema identifiers now match 1.1.0.

This resolves the offline declared-schema conflict without stripping required auth metadata. OpenAI packaging examples still cite 1.0.0: https://developers.openai.com/plugins/build/plugins . Acceptance of 1.1.0 by the OpenAI portal and actual clients is UNVERIFIED. Do not replace an approved or submitted package on this evidence.

Official intake remains the existing Sendar draft asdk_app_6abcbdf396348191a05fd8f2753a4afb at https://platform.openai.com/plugins . No new listing or maintainer issue is needed: upstream already resolved the schema contract. Existing owner verification, authorized synthetic host acceptance, secure reviewer access and actual walkthrough prerequisites remain. No new grants, terms, costs or customer sends.

Run verify.py, unittest discovery and schema-audit/check.py with jsonschema==4.25.1. Local checks establish structural validity and unchanged payload only, not host/portal approval. ChatGPT and Codex host evidence must remain separate.

## Publication propagation blocker
On 16 December the canonical 1.1.0 plugin and MCP schema URLs both returned HTTP 404, despite the official v1.1.0 Git tag. The frozen schemas match the tagged source exactly and local validation uses those snapshots. Do not treat a published source tag as a deployed schema URL or OpenAI parser support. Recheck site deployment and actual portal support before selecting this candidate for intake; preserve 1.1.3-preview.1. No maintainer chase needed during same-day propagation.
