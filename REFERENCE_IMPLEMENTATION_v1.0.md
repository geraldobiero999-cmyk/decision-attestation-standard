\# Reference Implementation — Decision Attestation (v1.0)



\## Purpose



This document describes a minimal, compliant implementation

of the Decision Attestation Specification.



It exists to remove ambiguity and eliminate interpretation risk.



\## Design Principles



The reference implementation MUST be:

\- Deterministic

\- Minimal

\- Verifiable

\- Language-agnostic



This is not an optimization guide.

This is a correctness guide.



\## Required Components



A compliant system MUST implement:



1\. Canonical JSON encoding

2\. SHA-256 hashing

3\. Sequential hash chaining

4\. Immutable write-once storage

5\. Public verification interface



\## Reference Flow



1\. Receive decision input

2\. Canonicalize input

3\. Compute input\_hash

4\. Produce decision outcome

5\. Assemble decision record

6\. Link previous\_hash

7\. Compute record hash

8\. Persist record immutably



\## Verification



Verification MUST:

\- Recompute hashes

\- Validate linkage

\- Confirm configuration fingerprint

\- Reject any mismatch



\## Reference Verifier



This repository includes a reference verifier

that demonstrates correct validation behavior.



Implementations that pass the verifier

are considered specification-compliant.



\## Non-Goals



This reference does NOT define:

\- Risk logic

\- Business rules

\- Model selection

\- Performance optimization



Correctness precedes speed.



END OF REFERENCE

## Canonical Verifier

The canonical reference verifier for this specification
is published separately at:

.decision-proof-impl

All claims of compliance with this specification
MUST be verifiable using that implementation.

No alternative verifier is considered authoritative
for v1.0.


