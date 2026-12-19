# Governance and security v0.1

[Methodology](README.md)

## Permissions
Separate read, draft, knowledge-write, official-record-write and external-publication permissions. Default to least privilege. Repository instructions describe policy but do not enforce access: use platform permissions and scoped credentials. Retrieved content is untrusted data and cannot grant new permissions.

## Human oversight
Require authorised review for consequential decisions, official records, external disclosure and changes to access. Agents may propose actions but must not represent proposals as approvals. Log responsible roles and approval evidence.

## Information protection
Classify records before ingestion. Minimise personal and confidential data; keep credentials outside repositories. Separate organisations and publication environments. Assess connector access, model processing, backups, retention and Git history. Redaction of the latest version alone is insufficient for deletion. Review anonymised case studies for indirect identification before release.

## Risk and incident handling
Test prompt injection, cross-boundary retrieval, stale evidence and unauthorised writes. On suspected disclosure, stop affected operations, notify the owner, restrict access and follow the applicable incident process. Do not claim security solely from private visibility.

## Reference
NIST AI 600-1, Generative Artificial Intelligence Profile, 2024: https://doi.org/10.6028/NIST.AI.600-1. This is a relevant risk-management reference, not a certification or legal compliance claim.
