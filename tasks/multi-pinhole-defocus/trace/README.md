# Redacted preparation trajectory

`preparation.jsonl` is a snapshot exported from the local Codex conversation,
beginning at the request to prepare the complete task package. It retains
user/assistant messages and tool calls/results. Internal reasoning,
system/developer instructions, session metadata and unrelated earlier work
are excluded. The selection is an explicit scope limitation, not a claim to
be the full historical session.

Home/workspace paths, session identifiers, email addresses, authentication
strings and signed URLs are redacted. The proposer-authorized public name
and affiliation are retained. Tool payloads include source changes and
validation results, including the initial failed optical cross-check and
its correction. The trajectory is a preparation record, not a solver run or
an independent review.

The snapshot necessarily ends before its own export and subsequent bundle
assembly. Current release evidence is also recorded in `../validation.txt`,
`../check_output.txt` and `../log.md`. Final publishing operations will be
added after approval rather than represented as already performed.

Earlier literature review and problem-selection discussion are summarized,
with sources and limits, in `../docs/literature.md` and `../log.md`; they are
not claimed to be verbatim transcript records in this snapshot.


`red-team.jsonl` records the subsequent adversarial review and the proposer's
correction to align the statement and scoring with the released optimization
tasks. It includes the removal of the intermediate global-optimality
requirement, parser fixes, automatic area normalization and scoring tests.
The same redaction and internal-reasoning exclusions apply.
