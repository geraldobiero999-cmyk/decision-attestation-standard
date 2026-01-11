\# Decision Attestation Specification — v0.1 (FROZEN)



\## 1. Purpose



This specification defines a deterministic, verifiable, and immutable system

for recording automated decisions.



It exists to ensure that:

\- Decisions can be independently verified

\- History cannot be rewritten

\- Operators cannot falsify outcomes

\- Trust is replaced by cryptographic proof



This specification governs proof, not policy.



\## 2. Scope



Applies to:

\- All decision records produced under declared versions

\- All audit logs claiming compliance

\- All verifiers distributed with this standard



Out of scope:

\- Business logic

\- Model selection

\- Risk calibration

\- Decision correctness



\## 3. Definitions



Decision Record:

A cryptographically linked object representing one decision.



Genesis Record:

The first record in a chain, with no predecessor.



Canonical Encoding:

JSON with sorted keys, UTF-8 encoded.



Hash:

SHA-256 digest.



\## 4. Decision Record Format (Canonical)



Each record MUST contain:



{

&nbsp; "decision\_id": "uuid or deterministic hash",

&nbsp; "decision\_version": "string",

&nbsp; "engine\_identity": "sha256(identity\_material)",

&nbsp; "config\_fingerprint": "sha256(config\_material)",



&nbsp; "input\_hash": "sha256(canonical\_input)",

&nbsp; "decision": "ALLOW | REVIEW | BLOCK",

&nbsp; "risk\_score": 0,

&nbsp; "rules\_triggered": \[],



&nbsp; "decided\_at": "ISO-8601 UTC",

&nbsp; "previous\_hash": "sha256 | empty for genesis",

&nbsp; "hash": "sha256(this\_record)"

}



\## 5. Hash Construction Rules



\### 5.1 Canonicalization



\- Keys sorted lexicographically

\- No insignificant whitespace

\- UTF-8 encoding only



\### 5.2 Record Hash



The hash field MUST be computed as:



SHA256(

&nbsp; canonical\_json(

&nbsp;   all fields EXCEPT "hash"

&nbsp; )

)



\### 5.3 Chain Integrity



\- previous\_hash MUST equal the prior record’s hash

\- Genesis records MUST use an empty string

\- Any mismatch INVALIDATES the chain



\## 6. Engine Identity



Each engine MUST expose a stable public identity hash.



The identity:

\- Does not include secrets

\- Does not change across deployments

\- Enables long-term recognition



\## 7. Configuration Fingerprint



Each record MUST embed a fingerprint derived from:

\- Decision version

\- Rules

\- Thresholds



This prevents silent changes.



\## 8. Determinism Guarantee



Identical input + identical configuration MUST produce identical output.



Deviation is non-compliance.



\## 9. Verification Procedure



A verifier MUST:

\- Recompute hashes

\- Validate linkage

\- Confirm canonical encoding

\- Confirm version and fingerprints



Failure at any step = INVALID.



\## 10. Immutability Assertion



Records MUST NOT be modified after writing.



History rewrites invalidate all successors.



\## 11. Legal Reliance Statement



This system enables independent verification.

It does not assert decision correctness.



\## 12. Version Lock



This document defines v0.1.

Any change requires a new version.



END OF SPECIFICATION



