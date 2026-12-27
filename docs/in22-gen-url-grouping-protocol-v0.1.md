# IN22-Gen Wikipedia URL Grouping Protocol v0.1

## Status and scope

**Proposed deterministic lexical grouping procedure; not yet frozen as an empirical partition protocol.** This protocol applies only to records with `source=wiki` and a populated `url`. It does not resolve Web/PDF document identity, create partitions, admit IN22-Gen, or establish independent Semantic Fidelity ground truth.

## 1. Raw-value preservation

- Preserve the acquired dataset unchanged.
- Preserve every original URL string in the audit/evidence record.
- Never overwrite a raw URL with its normalized key.
- Record normalization version and code commit alongside any future grouping manifest.

## 2. Lexical normalization

The implementation in `scripts/in22_gen_url_grouping.py` performs deterministic, offline normalization only:

1. Trim surrounding whitespace.
2. Accept only HTTP(S) URLs on the exact `en.wikipedia.org` host.
3. Normalize scheme and host to `https://en.wikipedia.org`.
4. Remove default ports (80/443).
5. Remove fragments.
6. Decode percent-encoded unreserved ASCII characters and uppercase retained percent escapes.
7. Remove trailing path slashes.
8. Preserve query strings unchanged apart from percent-escape normalization.
9. Require an article path beginning `/wiki/`.

Unsupported hosts, schemes, credentials, non-default ports, and non-article paths fail closed with `ValueError`. They must be investigated rather than silently coerced. In the current acquired profile, 17 records use `en.wikivoyage.org`; these are out of scope for this Wikipedia-only normalizer, not evidence of malformed data. They remain in the dataset and require a separately specified source-identity/grouping rule.

## 3. No automatic redirect or alias resolution

This version makes no HTTP requests and does not follow redirects. In particular, the two observed paths:

- `/wiki/Help:Maintainance_template_removal`
- `/wiki/Help:Maintenance_template_removal`

remain separate lexical groups. Similar spelling is not proof of canonical identity. If redirect resolution is later required, it must be implemented as a separate, logged acquisition step that records request URL, final URL, retrieval timestamp, status, and response evidence; it must not silently change this deterministic offline function.

## 4. Grouping rule

For each Wiki row with a non-empty URL:

- Compute the lexical key using the versioned function.
- Place rows with the same key in the same source group.
- Preserve original row indices and raw URL values in the resulting manifest.
- Do not split rows within one group across partitions.

Rows with `source=web`, blank URLs, `en.wikivoyage.org` URLs, or other unsupported URL values are not assigned a Wiki key by this function. They are not discarded or classified as invalid by that exclusion. They require a separately justified source-identity strategy. Context and domain are not substitutes for document identity.

## 5. Validation and safeguards

Run:

```bash
pytest -q tests/test_in22_gen_url_grouping.py
ruff check scripts/in22_gen_url_grouping.py tests/test_in22_gen_url_grouping.py
```

Tests cover scheme/host normalization, fragments, default ports, percent-encoding, trailing slashes, query preservation, invalid inputs, and the two maintenance-template paths remaining distinct.

The helper is read-only and returns grouping keys only. It does not assign partitions, remove records, change the source dataset, or alter the **NOT ADMITTED** status for confirmatory RQ1 evaluation.

## 6. Limitations

Lexical normalization is not canonical page identity. It does not establish that different paths redirect to the same article, account for page moves, or identify source documents for the Web subset. Before confirmatory use, the researcher must decide whether offline lexical grouping is sufficient for the intended leakage-control claim or whether independently recorded redirect evidence is required. Any unresolved Web-source identity limitation must be disclosed.
