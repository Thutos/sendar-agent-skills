# Sendar Codex review — 1.1.2-preview.1

Prepared by Sendar for technical review. Experimental, not a public directory listing.
Preserves the prior Codex candidate and Claude approval artifacts. Reuses existing MCP configuration and three unchanged skills; corrects setup retry guidance. Both manifests carry the same proposed review cases.

## Installation and first run
Use an isolated Codex configuration and a local marketplace pointing at this directory.
Install sendar from that marketplace, then start a new host session. Confirm four skills
and the remote Streamable HTTP endpoint https://sendar.app/api/mcp are discovered.
No credentials are bundled. Account connection needs owner-controlled OAuth consent;
installation does not authorize connection, grant changes, DNS changes or sending.

## Working examples
With an existing authorized read-only connection, ask “Show my Sendar setup status without changing anything.”
Expect get_setup_status. Ask “List my Sendar sending domains without modifying DNS.”
Expect list_domains. The manifest supplies five positive and three negative reviewer cases.
These are proposed test cases, not executed results. Do not run history/status cases on
customer data; use a dedicated synthetic fixture account. Do not send real email.

## Submission
Official route: https://platform.openai.com/plugins — use the existing Sendar identity/draft,
not a duplicate listing. Business/owner verification remains open. Finish safe host acceptance,
reviewer fixture access and a reviewer-accessible demonstration recording before submission.
Do not put credentials or reviewer instructions in ZIP metadata. Upload is not approval;
review approval is not publication. Preserve ChatGPT and Codex host evidence separately.

Privacy: https://sendar.app/privacy · Support: https://sendar.app/contact
Sources checked 2026-11-08: https://developers.openai.com/plugins/build/plugins
and https://developers.openai.com/plugins/deploy/submission


## 1.1.3-preview.1 host compatibility correction
Sendar experimental candidate. Uses documented Codex compatibility layout only, because the prior mixed portable candidate loaded skills but exposed no MCP servers in actual host plugin/read. Root .mcp.json declares the unchanged HTTPS Sendar endpoint. No secrets or grants included. OAuth, safe synthetic reviewer execution, demo and portal prerequisites remain; not submitted, approved or publicly listed. Previous archives unchanged.


## 1.1.4-preview.1 OAuth submission correction
Prepared by Sendar, not affiliated with OpenAI. Adds required explicit OAuth type, DCR mode and public authorization/token/registration endpoints to the Codex compatibility .mcp.json. No scopes, headers, secrets or account grants added. Four skills, five positive/three negative cases and the HTTPS MCP endpoint are unchanged. Prior 1.1.3-preview.1 preserved. Actual OAuth/tool/reviewer execution and existing portal prerequisites remain unverified; not officially submitted, approved or listed. Source: https://developers.openai.com/plugins/deploy/submission (checked 2026-12-26).
