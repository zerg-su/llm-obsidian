# Address Validation (DragonScale Mechanism 2) — полная спецификация

Read on demand из wiki-lint check 9. Канонические правила классификации, 6 проверок и формат секции отчёта.

## Address Validation (DragonScale Mechanism 2)

**Mandatory.** Every new non-exempt page needs an address from `./scripts/allocate-address.sh`; `vault-write.py` rejects a post-rollout content page without it. Exempt types are those in `ADDRESS_EXEMPT_TYPES` (`scripts/vault_schema.py`). Always run the checks below.

Rollout cutoff: `ADDRESS_CUTOFF` (2026-04-23) in `scripts/vault_schema.py`. Pages with `created:` before it are legacy.

### Classification rule (applied per page)

Before validating anything, classify the page:

| Classification | Criteria |
|---|---|
| **Exempt** | `type` is in `ADDRESS_EXEMPT_TYPES` (`scripts/vault_schema.py`), or the file is not written as a page (`log.md`, generated `_index.md`, non-`.md` files). Fold pages use `fold_id`. Address not required. |
| **Post-rollout (must have address)** | `type` is not in `ADDRESS_EXEMPT_TYPES` AND frontmatter `created:` date is >= `ADDRESS_CUTOFF`. |
| **Legacy (backfill-eligible)** | `type` is not in `ADDRESS_EXEMPT_TYPES` AND frontmatter `created:` date is < `ADDRESS_CUTOFF`. Address not required until backfill. |

Take `ADDRESS_EXEMPT_TYPES` and `ADDRESS_CUTOFF` from `scripts/vault_schema.py`; the writer enforces them. A page with wrong or missing `created:` metadata is fixed in its frontmatter, not grandfathered.

### Validation checks (run in order)

1. **Format check**: any page with `address:` set must match one of:
   - `^c-[0-9]{6}$` — post-rollout creation address.
   - `^l-[0-9]{6}$` — legacy-backfill address.
   - Pages under `wiki/folds/` use `fold_id`, not `address`; do not apply the `c-`/`l-` regex there.

2. **Uniqueness check**: no two pages share the same address value. Report both paths.

3. **Counter consistency**: `./scripts/allocate-address.sh --peek` returns the next counter value. Every observed `c-NNNNNN` must satisfy `NNNNNN < peek_value`. Violation = counter drift. A `peek_value` greater than `highest_observed + 1` is a permitted reservation/deletion gap (warning only), not an error and not a reason to reuse an address.

4. **Post-rollout enforcement**: every page classified as "post-rollout (must have address)" that LACKS the `address:` field is a lint **error**, not informational. This prevents the silent-regression path where a new page skips address assignment.

5. **Legacy identification**: every page classified as "legacy" that LACKS an address is informational. The lint report lists them under "Pending backfill" with total count.

6. **Address-map consistency** (`.raw/.manifest.json`): for every page path in `address_map`, the page must exist and its frontmatter `address` must match the mapping. Mismatches are errors (either a rename dropped the map update, or a manual edit diverged).

### Lint posture summary

- Pages that HAVE an address with bad format: **error**.
- Pages that HAVE colliding addresses: **error**.
- Pages classified **post-rollout** WITHOUT an address: **error**.
- Pages classified **legacy** WITHOUT an address: **informational** (expected).
- Meta, fold, and daily (`type: daily`) pages without `address`: **ignored** (not applicable).
- Counter drift (observed counter >= peek): **error**.
- Address-map mismatch: **error**.

Lint only observes. Do NOT auto-assign missing addresses during lint. Assignment is `wiki-ingest`'s responsibility only.

### Output section in the lint report

```markdown
## Address Validation

- Counter state: `$(./scripts/allocate-address.sh --peek)`
- Highest c- address observed: c-XXXXXX
- Post-rollout pages checked: N (X passing, Y errors)
- Legacy pages pending backfill: M

### Errors
- [[Page Name]]: invalid address format `{value}`. Expected `c-NNNNNN` or `l-NNNNNN`.
- [[Page A]] and [[Page B]] share address `c-000042`.
- [[Post-Rollout Page]]: missing address. Page created 2026-04-25 (post-rollout); address required. Run wiki-ingest or manually run `./scripts/allocate-address.sh` and add to frontmatter.
- [[Page Name]] has address `c-000100` but counter peek is `50`. Counter drift; run `./scripts/allocate-address.sh --rebuild`.
- `.raw/.manifest.json` maps `wiki/foo.md` -> `c-000010` but page frontmatter has `c-000012`. Resolve mismatch.

### Pending backfill (informational)
- M legacy pages without addresses (`created:` before `ADDRESS_CUTOFF`).
```

---
