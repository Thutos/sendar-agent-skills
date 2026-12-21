# Declared-schema audit — 15 December 2026

Prepared by Sendar. Audit tooling revision 0.1.0; candidate remains 1.1.3-preview.1.

The two adjacent schema snapshots were fetched from their canonical `$id` URLs on 15 December 2026. Exact schema and candidate hashes are retained in result.json. Validate offline with Python and requirements.txt in an isolated venv:

```
python check.py
python -B -m unittest discover -s . -v
```

`check.py` intentionally exits **1**: plugin.json passes, but mcp.json fails its declared portable schema. That schema's streamable HTTP server has additionalProperties=false and does not allow extensions. The regression test removes extensions only from an in-memory copy to identify the conflict; it never rewrites the candidate.

Current primary OpenAI documentation explicitly requires remote-server extensions.com.openai.auth, including authorizationUrl, tokenUrl and DCR registrationUrl:

- https://developers.openai.com/plugins/build/plugins
- https://developers.openai.com/plugins/deploy/submission
- https://developers.openai.com/plugins/deploy/submission-errors

Do not strip required auth fields, invent an alternate schema, or describe the candidate as fully portable-schema compliant. The frozen package is preserved. Portal interpretation remains unverified; retain both findings for the existing draft's review. This audit does not establish rejection by the OpenAI portal and introduces no new owner approval request. Existing owner verification, secure reviewer access and actual host gates still apply. No OAuth, grant, model task, email send, new platform intake or approval occurred.
