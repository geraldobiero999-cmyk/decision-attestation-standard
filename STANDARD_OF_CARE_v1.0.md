\# Standard of Care — Decision Attestation (v1.0)



\## Purpose



This document defines the minimum acceptable standard of care

for systems that produce automated decisions with legal,

financial, or operational impact.



Failure to meet this standard constitutes negligent operation.



\## Applicability



This standard applies to any system that:

\- Automates approvals, denials, or classifications

\- Produces decisions affecting users, customers, or counterparties

\- Operates in regulated or high-risk domains



\## Required Controls



A compliant system MUST:



1\. Produce immutable decision records

2\. Cryptographically link records in sequence

3\. Expose a verifiable decision format

4\. Permit independent third-party verification

5\. Prevent retroactive modification

6\. Declare explicit decision versions

7\. Embed configuration fingerprints



\## Prohibited Practices



The following constitute non-compliance:



\- Mutable audit logs

\- Undeclared rule changes

\- Non-verifiable decisions

\- Operator-controlled history

\- Opaque decision formats



\## Evidence of Compliance



Compliance is demonstrated by:

\- Conformance to the Decision Attestation Specification

\- Availability of a reference verifier

\- Successful third-party verification



\## Legal Position



Systems failing to meet this standard:

\- Cannot prove historical integrity

\- Cannot demonstrate non-repudiation

\- Operate below industry-grade assurance



This document defines minimum care, not best effort.



END OF STANDARD



