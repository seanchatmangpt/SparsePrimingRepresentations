# code-alignment — SparsePrimingRepresentations v26.11.17

Standing: PASS

## Identity
- Path: `/Users/sac/SparsePrimingRepresentations`
- Branch at generation: main
- HEAD: 39f78b77cc90b82879e3adae2f0f3fa4a42c88d8
- Tracked files: 18
- Tracked docs markdown: 3

## Build manifests (tracked at the commit above)
- `README.md`

## Top-level layout (tracked file counts)
- `.`: 6
- `__pycache__`: 1
- `docs`: 3
- `examples`: 6
- `tests`: 2

## Prior doc waves
- `docs/jira/v26.9.19`
- `docs/jira/v26.11.16`

## Falsifiers
- Any tracked path above absent at HEAD, or a count differing from `git ls-files`.
- HEAD sha not equal to or an ancestor of the live HEAD.

## Acceptance
```bash
python3 ~/zcode-cli/scripts/docs_v261117.py validate /Users/sac/SparsePrimingRepresentations
```
Expected: exit 0 and `PASS`.

## See Also
- `~/zcode-cli/scripts/docs_v261117.py`
