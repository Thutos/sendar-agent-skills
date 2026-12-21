"""Offline declared-schema check. Does not normalize, strip or upload candidate fields."""
import hashlib
import json
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent


def errors(schema, document):
    Draft202012Validator.check_schema(schema)
    return [dict(path=list(e.absolute_path), message=e.message)
            for e in sorted(Draft202012Validator(schema).iter_errors(document), key=lambda e: str(e.path))]


def audit():
    results = {}
    for name in ('plugin', 'mcp'):
        schema_bytes = (ROOT / f'{name}.schema.json').read_bytes()
        candidate_bytes = (ROOT.parent / 'package' / f'{name}.json').read_bytes()
        failures = errors(json.loads(schema_bytes), json.loads(candidate_bytes))
        results[name] = dict(schema_url=f'https://agent-plugins.org/schemas/1.0.0/{name}.schema.json',
            schema_sha256=hashlib.sha256(schema_bytes).hexdigest(),
            candidate_sha256=hashlib.sha256(candidate_bytes).hexdigest(),
            valid=not failures, errors=failures)
    return dict(check='declared_portable_schemas', checked_on='2026-12-15',
        results=results, portable_schema_pass=all(r['valid'] for r in results.values()),
        host_test=None, official_submission=False,
        scope='Offline schema validation only. Keep required OpenAI auth metadata. Neither portal compatibility nor host acceptance inferred.')


if __name__ == '__main__':
    result = audit()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result['portable_schema_pass'] else 1)
