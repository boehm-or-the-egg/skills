# Privacy and Rights Protocol

This is an operational safeguard, not legal advice.

## Authorization gate

- Confirm that the user authored each included document or has a license or explicit permission for the requested modeling purpose.
- Record the permitted purpose and any limits before reading source text. If provenance or permission is unresolved, stop and quarantine the material.
- Do not treat permission to possess or read material as permission to imitate it, publish it, use it for training elsewhere, or retain it.

## Minimize the corpus

- Use only documents and metadata necessary for the stated purpose.
- Exclude signatures, addresses, contact data, quoted messages, attachments, allegations, and third-party intimate material unless each item is strictly needed and specifically authorized.
- Tag collaborator, editor, translator, and AI contributions. Do not attribute mixed text solely to the user.
- Prefer redacted or separated source copies when removal does not defeat the analysis. Record exclusions without copying excluded prose.

## Processing and derived data

- Keep processing local when that is the chosen workflow; do not send material to another service or purpose without permission.
- The shipped profile stores document hashes and derived metrics, never raw prose or source paths. Comparison and drift reports must follow the same minimization rule.
- Treat hashes, metrics, profiles, and reports as potentially sensitive because they can reveal corpus membership or behavioral patterns.

## Retention decision

Before analysis, record one choice for raw sources and one for derived artifacts:

| Decision | Required action |
|---|---|
| Session-only | Delete working copies and derived artifacts after delivery and verification |
| Retain locally | Name the location, purpose, access boundary, and review/deletion date |
| Reuse later | Obtain permission for that reuse; do not infer it from the current task |
| Revoke or narrow | Stop affected processing, delete material within control, and rebuild any profile that depended on it |

Request re-consent when the purpose, audience, corpus, destination, or retention changes. Explain what was deleted and what cannot be recalled from systems outside the workflow's control.

## Boundaries and escalation

- Do not infer protected traits, demographics, health, psychology, intent, identity, or authorship from the corpus or profile.
- Refuse close imitation of any named third party, living or dead. Offer high-level non-identifying traits or model the user's own authorized voice instead.
- Distinguish private analysis from publication or distribution risk. For contracts, employment, defamation, biometric or privacy law, contested ownership, minors, or regulated data, pause and recommend qualified legal or privacy advice.

## Incident response

If raw prose or a source path unexpectedly appears in a derived profile or report: stop; do not copy, share, or build on the artifact; remove the affected artifact from the workflow; determine the source and scope; confirm authorization and retention again; then rebuild and recheck before use.
