# Preliminary Ethics, Privacy and Data-Management Assessment v0.1

**Status:** Investigator-prepared screening for supervisor/institutional review. This is not an ethics approval, exemption certificate, legal opinion, or authorization to acquire data or conduct research.

**Scope assessed:** This version screens the proposed bounded OpenAlex scholarly-metadata source and synthetic software fixtures only. The IN22-Gen/IN22-Conv candidate was identified after this assessment and is **not covered by the current determination request**. It must be added to an institutional review/update before any IN22 access, download, processing or annotation. This assessment does not automatically cover wider LENS activities, enterprise deployments, interviews, surveys, practitioner panels, employee data or other human-participant research.

## 1. Determination sought

The baseline study is proposed to use a small, bounded sample of publicly accessible scholarly-work metadata and synthetic software fixtures. It will not recruit participants, conduct interviews or surveys, collect participant responses, access private enterprise records, or process confidential employer/customer information.

The investigator should obtain a written institutional determination on whether this narrowly defined activity requires ethics review, qualifies for an exemption/non-human-participant determination, or requires another privacy or research-governance review. Public availability and provider licensing do not, by themselves, determine institutional ethics status. No exemption is self-declared here.

## 2. Data classification and scope

| Data class | Treatment |
|---|---|
| OpenAlex Work ID and DOI | Retain for stable record identification and traceability |
| Work title, publication date and work type | Retain, subject to sample inspection |
| Primary location/source metadata | Retain only selected metadata; do not download linked content |
| Topic identifiers and referenced-work IDs | Retain for structured relationships |
| Author names, ORCIDs, authorship details and institutional affiliations | Exclude; not required for current RQ1–RQ3 benchmark |
| Abstracts, full text, PDFs and publisher-hosted content | Exclude |
| Private enterprise records, customer/employee data, credentials and production logs | Prohibited under this scope |
| Interviews, surveys, observations and participant responses | Not part of baseline protocol |
| Synthetic fixtures | Retain separately; label as synthetic, never empirical ground truth |

Bibliographic records can contain information about identifiable authors. The design therefore applies data minimisation rather than assuming public availability means personal-data-free.

## 3. Ethics screening

### Baseline computational study
If restricted to public scholarly metadata and synthetic fixtures:
- no recruitment, intervention, interview, survey or observation is planned;
- no participant consent process is required by the proposed design because no participants are recruited;
- no private/confidential enterprise information is collected;
- authors are not contacted, profiled, ranked or evaluated;
- no decisions are made about individuals.

This supports a request for an institutional exemption/non-human-participant determination; it does not establish that the institution will grant one.

### Separate review required before scope expansion
Seek a new or amended determination before recruiting the 30–60 evaluators contemplated in the earlier research proposal; conducting practitioner interviews, surveys, usability studies or observations; collecting identifiable participant information or recordings; accessing private enterprise/employee/customer records; or using restricted/non-public sources.

If practitioner evaluation is retained, prepare a separate protocol covering recruitment, participant information, informed consent, voluntary participation, withdrawal, compensation (if any), instruments, pseudonymisation, recording/transcription, retention and deletion. Do not combine that activity with the public-metadata exemption request.

## 4. Privacy and data minimisation

1. Request only Work ID, DOI, title, publication date, work type, primary location, topics and referenced-work identifiers.
2. Do not request authorships, author names, ORCIDs or institutional affiliations.
3. Do not retrieve abstracts, full text, PDFs, publisher pages or linked document content.
4. Use records only for the stated scholarly-metadata transformation benchmark.
5. Do not enrich records with social-media, employment, contact, demographic or other personal datasets.
6. Do not intentionally collect sensitive personal information.
7. Keep synthetic fixtures distinct from provider-derived observations.
8. Inspect the sample for unexpected personal or sensitive content; exclude anomalous records and record the reason.

## 5. Storage, security and access

Before acquisition, designate an institution-approved storage location and named custodian. Apply encryption at rest and in transit where supported, least-privilege access, MFA, encrypted backups, separation of raw responses from public code/manifests, and an access log/evidence index.

Do not place credentials, private identifiers or confidential data in Git. Do not upload raw records to public repositories, general-purpose AI services or unapproved third-party processors. If institutional storage is unavailable, obtain written approval for an alternative before acquisition. Do not assume a personal device, consumer cloud drive or hosting region is approved.

## 6. Retention, deletion and cross-border handling

Follow the DBA institution's research-records retention policy and applicable requirements. Before acquisition, record the approved retention period, trigger date, custodian and disposal method; this assessment does not invent a retention duration.

At the end of the approved period, delete raw responses, working copies and backups under institutional procedures, subject to any research-integrity hold. Preserve only permitted records such as citations, code, non-identifying aggregate results and cryptographic digests.

Keep data in institution-approved storage. Do not transfer data to another country, external cloud, collaborator or processor without institutional approval and applicable safeguards. The current protocol does not require cross-border transfer or third-party processing.

## 7. Publication and release

- Publish code, schemas, protocols and synthetic fixtures under the repository licence.
- Publish source citations, acquisition parameters and non-sensitive manifests only after disclosure review.
- Do not publish raw data by default; assess necessity and permission first.
- Do not redistribute linked scholarly content or third-party material.
- Recheck exact OpenAlex terms at acquisition and distinguish OpenAlex metadata rights from rights in underlying works/locations.
- Report metadata incompleteness, errors and bias; cryptographic integrity does not establish factual truth.

## 8. Preliminary risk assessment

| Risk | Initial rating | Control | Residual risk |
|---|---|---|---|
| Incidental author-related information | Low–moderate | Exclude authorship fields; inspect sample; no profiling/linkage | Low, subject to inspection |
| Copyright/licence confusion | Moderate | Metadata-only scope; exclude content; dated terms review | Low–moderate |
| Confidential data ingestion | Low | Public API only; private sources prohibited; sample review | Low |
| Unauthorised disclosure | Moderate | Approved storage, encryption, least privilege, no raw public release | Low–moderate |
| Re-identification/linkage | Low | No individual analysis or enrichment; minimise fields | Low |
| Scope creep into human-participant research | Moderate | Separate protocol and prior review gate | Low if enforced |
| Cross-border transfer/third-party processing | Low | No transfer/processor use without written approval | Low |

These are qualitative investigator estimates, not an institutional risk classification.

## 9. Conditions precedent to acquisition

Do not execute `openalex_acquisition.py` until all are recorded. Do not access or download IN22-Gen/IN22-Conv until the IN22-specific review and access conditions have also been approved:
- [ ] Supervisor confirms the RQ1–RQ3 baseline excludes human-participant activities.
- [ ] Institution issues a written ethics review, exemption or non-human-participant determination.
- [ ] Institution confirms the required privacy/data-management review route.
- [ ] Approved storage, custodian, access list, backups and retention/deletion schedule are documented.
- [ ] Cross-border and third-party processing position is confirmed.
- [ ] Current provider terms and exact API response fields are checked.
- [ ] Sample inspection and exclusion procedure is ready.
- [ ] Dataset admission decision is signed and entered in the source register.
- [ ] For IN22 specifically: institutional review has been updated to include the dataset, its Hugging Face access gate and account-information sharing condition; exact CC-BY-4.0 terms and attribution have been checked; the exact revision and selected language configurations are recorded; and the dataset is formally admitted before download/annotation.

## 10. Relationship to supplied research documents

This assessment operationalises the supplied *LENS DSRM Testing and Experimental Design Plan*: its case-level rights/consent ledger, Section 9 evidence records, Section 10 privacy/confidentiality controls and G3 ethics/access gate. It also aligns with the earlier LENS research proposal's commitments to avoid unnecessary personal data, obtain informed consent if evaluators are recruited, minimise/pseudonymise identifiers, secure data and use synthetic or appropriately anonymised enterprise scenarios unless explicit authorization is obtained.

The earlier proposal's contemplated 30–60 evaluators is not included in this baseline metadata-only protocol. If retained in the DBA thesis, it requires a distinct ethics submission or formal amendment before recruitment.

## 11. Decision record

| Decision | Current position |
|---|---|
| Baseline design | Computational; public scholarly metadata plus synthetic fixtures |
| Human participants | None in baseline |
| Private enterprise data | Excluded |
| Author-level data | Excluded by field minimisation |
| Abstracts/full text/PDFs | Excluded |
| Preliminary risk view | Low–moderate, subject to sample inspection and institutional classification |
| Ethics status | Written institutional determination pending |
| Privacy/data-management status | Controls specified; institutional confirmation pending |
| Acquisition authorization | Not granted by this document |
| Pilot/confirmatory authorization | Not granted by this document |

**Investigator conclusion:** The narrow computational study appears suitable to submit for an institutional exemption/non-human-participant determination, with privacy and data-management controls specified above. No claim is made that it is exempt until the institution confirms this in writing.
