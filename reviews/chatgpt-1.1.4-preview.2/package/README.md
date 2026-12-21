# Sendar ChatGPT review — 1.1.4-preview.2

Prepared by Sendar. Experimental review candidate, not approved, uploaded or publicly listed.
Derived from the existing Codex 1.1.1-preview.1 candidate and original universal 1.1.0 package; this is not a second directory listing. Existing Codex and Claude artifacts are unchanged.

## Setup and examples
Use only an existing isolated synthetic Sendar review account and an already authorized connection. No account, credentials or new security grant is created by this package. No live customer data or real email sends are allowed during this programme.

The bundled MCP configuration retains existing OAuth declarations unchanged; its default scopes include write permissions. Do NOT approve new consent as part of this run. The first four proposed cases need only existing read access; the fifth is a fully specified synthetic preview. Imported cases are proposals, not execution evidence. Do not call setup/write/send tools while testing them.

Ask “Show my Sendar setup status without changing anything.” Expect get_setup_status.
Ask the exact synthetic preview prompt in plugin.json. Expect preview_email, preview:true and sent:false; no delivery claim or send. The source preview does not generate an idempotency key. Retry guidance has been corrected accordingly; it is not a new API contract.

## Official submission
Use https://platform.openai.com/plugins and the existing rejected Sendar draft asdk_app_6abcbdf396348191a05fd8f2753a4afb. Do not duplicate it. Owner/business verification is unresolved; see the existing owner task chatgpt-sendar-owner-verification.

Before uploading/resubmitting: complete verification, actual ChatGPT discovery and five positive/three negative test cases using the dedicated synthetic account, capture the actual walkthrough and enter reviewer access in the secure dashboard only. Do not put credentials or private reviewer instructions in this ZIP. A recording of a mock fixture is not ChatGPT host evidence. No claim that this packet alone is submission-ready.

Keep ChatGPT and Codex host results separate. Record upload receipt, review decision, publish action, public listing and released availability separately. Local integrity validation is none of these.

Sources checked 2026-11-07:
- https://developers.openai.com/plugins/build/plugins
- https://developers.openai.com/plugins/deploy/submission

Privacy: https://sendar.app/privacy · Support: https://sendar.app/contact

OAuth submission metadata now includes explicit public authorization, token and registration endpoints. This does not authorize a connection or establish host acceptance.

Targets published Agent Plugins 1.1.0 for per-server extensions. OpenAI portal/host support for this schema version is unverified; retain the prior candidate. OAuth payload, scopes, skills and case definitions are unchanged.

Metadata-only correction on 21 December 2026: publication release notes now identify this exact package version and schema change. Prior frozen candidate is preserved.
