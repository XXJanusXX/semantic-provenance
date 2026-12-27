# IN22-Gen local acquisition on macOS

This procedure downloads AI4Bharat/IN22-Gen to your Mac, pins the exact Hugging Face dataset commit, stores an untouched local copy, and creates a SHA-256 acquisition manifest. It does **not** commit dataset files to Git.

## 1. Prerequisites

From the repository root:

```bash
python3 --version
```

Python 3.11 or newer is required. Create or activate the repository virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Install the project and its research acquisition dependencies:

```bash
pip install -e ".[research]"
```

Authenticate with a CLI supported by the declared `huggingface_hub>=0.26` floor:

```bash
huggingface-cli login
huggingface-cli whoami
```

The `hf auth` command family is available in newer Hugging Face Hub releases, but is not assumed by this setup because the minimum supported release is 0.26.x.

Before authenticating, open https://huggingface.co/datasets/ai4bharat/IN22-Gen in your browser, sign in, review the current gated-access terms, and accept them only if you agree. The CLI cannot accept terms on your behalf.

## 2. Run acquisition

From the repository root:

```bash
python scripts/acquire_in22_gen.py
```

The script resolves the current dataset HEAD to an exact commit SHA, downloads the provider repository snapshot at that revision, loads the same revision as a `datasets` object, and stores both separately:

```text
data/external/in22_gen/
├── acquisition-manifest.json
├── provider_snapshot/
│   └── ... original pinned provider repository files ...
└── dataset/
    └── ... Hugging Face save_to_disk representation ...
```

The manifest records distinct SHA-256/size inventories for the provider snapshot and decoded dataset, as well as the resolved revision, retrieval timestamp, split names, row counts, feature names/types, and dataset fingerprints. The provider snapshot and decoded dataset are separate representations; do not treat one inventory as a substitute for the other.

To retain a second acquisition separately, choose a new output directory:

```bash
python scripts/acquire_in22_gen.py --output data/external/in22_gen_reacquisition_YYYYMMDD
```

Do not overwrite an existing acquisition. Preserve it as evidence.

## 3. Inspect the result

```python
import json
from pathlib import Path
from datasets import load_from_disk

root = Path("data/external/in22_gen")
manifest = json.loads((root / "acquisition-manifest.json").read_text())
print("Revision:", manifest["resolved_revision"])
print("Splits:", manifest["splits"])

ds = load_from_disk(str(root / "dataset"))
print(ds)
for split_name, split in ds.items():
    print(split_name, len(split), split.features)
    print(split[0])
```

Share the terminal output and `acquisition-manifest.json` with the research workflow. The script stages downloads in a temporary sibling directory and only promotes the completed acquisition to the requested output path; access or download failures before promotion do not leave an empty default output directory. Inspect any retained staging directory after an interrupted process. Do not upload the licensed dataset payload to GitHub. The manifest may be committed after review if it contains no credentials, personal data, or provider-restricted metadata.

## 4. Important research controls

- Acquisition is not dataset admission. The admission record remains pending until rights/access, exact revision, file inventory, integrity, schema, alignment, duplicate, missingness, partition-leakage and research-scope checks are completed.
- Do not treat translations as semantic-fidelity gold labels automatically.
- Keep all aligned variants and transformed versions of a source sentence in the same partition.
- The principal researcher performs the initial reference assessment and analysis. The supervisor-led two-annotator/third-person-adjudication review is a separate post-analysis stage before the dissertation conclusion.
- Never commit raw dataset files, Hugging Face tokens, local cache files or credentials.


## 5. Targeted grouping and provenance diagnostics

After acquisition and the initial profile, run the read-only grouping audit:

```bash
python -m py_compile scripts/audit_in22_gen_groups.py
python scripts/audit_in22_gen_groups.py
```

The audit reports source/domain URL coverage, context-group consistency, language-column duplicate counts, and word-count diagnostics. Its targeted inspection sections print every multi-row context group that crosses domains, every multi-row context group containing multiple non-empty URLs, and the row-level records for repeated Tamil values. English and Tamil excerpts are included to support manual source-record inspection.

This diagnostic does not establish document identity, select a partition key, create partitions, assign labels, exclude records, or admit the dataset. Review the output against authoritative provider metadata and record each disposition in the versioned research protocol before any partitioning.


The audit also prints a Wikipedia article-URL grouping profile (unique raw URLs, group-size distribution, and repeated-URL row groups). This is a diagnostic inventory only: it does not canonicalize redirects or automatically create partitions. For the repeated Tamil value, it prints the full context excerpt and whether the row's English candidate sentence occurs within that context, to help distinguish a candidate alignment defect from a context-window interpretation issue.

## 6. Deterministic Wikipedia URL grouping

The lexical grouping helper and its protocol are documented in `docs/in22-gen-url-grouping-protocol-v0.1.md`. It performs offline normalization only; it does not follow redirects or infer alias equivalence.

Run its focused tests:

```bash
pytest -q tests/test_in22_gen_url_grouping.py
ruff check scripts/in22_gen_url_grouping.py tests/test_in22_gen_url_grouping.py
```

The read-only grouping audit now also prints a `DETERMINISTIC WIKIPEDIA URL NORMALIZATION PROFILE`. Review the normalized group count, group-size distribution, any fail-closed normalization errors, and any cases where distinct raw URLs collapse to one lexical key. This output remains diagnostic: it does not create partitions or change admission status.
