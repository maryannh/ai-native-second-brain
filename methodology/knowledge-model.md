# Knowledge and evidence model v0.1

[Methodology](README.md)

Six record types: context, evidence, decision, capability, connection and gap. A record may link to other types rather than duplicate their contents.

## Minimum record fields
Stable identifier or path; title; type; scope; status; source reference where applicable; source date and recorded date; last verification date where applicable; responsible role; summary; unresolved questions; related records. Unknown values must remain unknown. A source reference may be an access-controlled locator.

## Evidence states
Unverified, verified against source, disputed, superseded, unavailable. Verification establishes what a source says, not necessarily its truth, authority or current applicability. Record these separately. A draft is not an adopted decision; a located file is not a reviewed file.

## Authority
Authority depends on the claim and jurisdiction. A formally approved record may establish a decision; an invoice may establish a billed amount; neither necessarily establishes payment or implementation. Where sources conflict, preserve both, record the conflict and request resolution from the responsible role.

## Synthetic example
A fictional association's equipment policy draft is located, but adoption evidence is absent. Record the draft as reviewed, adoption as unknown, and create a gap requesting the approved minutes. Do not label the policy effective.

## Provenance
W3C PROV distinguishes entities, activities and agents. Our lightweight records capture analogous source, transformation and responsibility information without requiring RDF or claiming PROV conformance. See https://www.w3.org/TR/prov-dm/ and https://www.w3.org/TR/prov-primer/.
