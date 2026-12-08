# Experimental ChatGPT OAuth metadata correction — 1.1.3-preview.1

Prepared by Sendar. Not OpenAI approval, listing or host acceptance. Prior 1.1.2-preview.1 remains unchanged in its own directory. Repository root remains the older release.

Current primary requirements: https://developers.openai.com/plugins/deploy/submission#configure-authentication-for-submission and https://developers.openai.com/plugins/build/plugins#use-automatic-oauth-client-registration (checked 8 December 2026). Public OAuth submissions require explicit authorizationUrl, tokenUrl and, for DCR, registrationUrl even when discovery exists. Prior candidate omitted all three.

The three exact HTTPS endpoints come from https://sendar.app/.well-known/oauth-authorization-server read on 8 December 2026. No registration request, OAuth flow, grant, model call or email send performed. Existing skills, scopes and five positive / three negative case definitions unchanged. Scope eligibility and actual case execution still require host/portal review; unchanged domain scopes are not asserted to be supported by discovery.

Run `python3 reviews/chatgpt-1.1.3-preview.1/verify.py` and `python3 -m unittest discover -s reviews/chatgpt-1.1.3-preview.1 -v`. Offline byte/inventory and endpoint regressions only, not full schema or host acceptance.

Use the existing Sendar draft at https://platform.openai.com/plugins once owner verification, authorized synthetic host context, secure reviewer access, accessible actual walkthrough and required truthful attestations are complete. Do not duplicate intake, grant new access, accept terms or incur costs. Credentials belong only in secure review details, never this package. Portal receipt, approval and public publication remain separate and unconfirmed.
