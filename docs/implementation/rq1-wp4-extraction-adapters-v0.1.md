# RQ1 WP4 — ontology/model extraction adapter contracts

**Status:** interface and synthetic-test increment v0.1.0; no external model or ontology runtime is included.

## Adapter separation

The deterministic structured-record adapter remains the baseline. This increment adds two injected adapter boundaries:

- `OntologyCandidateAdapter`: accepts a caller-supplied ontology lookup function and returns zero, one or multiple candidates per declared field.
- `ModelCandidateAdapter`: accepts a caller-supplied model inference function and a declared model identifier. No vendor SDK, network request or model is bundled or invoked here.

Both return candidate records with adapter ID/version, status, optional confidence, evidence reference and rationale. Multiple ontology matches remain AMBIGUOUS and are not silently collapsed.

## Candidate versus ground truth

Adapter outputs are candidate extractions only. They are not annotations, adjudicated labels or independent ground truth. Confidence is an uncalibrated adapter-supplied value and must not be interpreted as a probability of correctness. A candidate projection exposes only a single EXTRACTED candidate; missing, ambiguous and failed candidates remain absent and must not be converted into semantic truth.

Independent annotation/adjudication must be conducted through a separate protocol and evidence store. Detector/adapters must not validate themselves against their own output.

## Scope limitations

- No actual ontology service, LLM, translation model or language-specific parser is integrated.
- No claim of Tamil/Dravidian or multilingual extraction performance is made.
- No confidence calibration, inter-annotator agreement or ground-truth agreement is measured.
- Synthetic tests verify adapter contracts only and do not support H1-H4.
- Model identity/version and prompt/configuration provenance must be captured by a future deployment wrapper before empirical use.

## Research controls

The deterministic adapter remains the reproducible structured-data baseline. Ontology and model adapters are optional, independently versioned treatment components. Any future comparative experiment must predefine model/provider versions, prompts, decoding parameters, ontology release, language coverage, failure handling and data splits in the approved protocol. No dataset processing, pilot or confirmatory execution is authorized by this PR.
