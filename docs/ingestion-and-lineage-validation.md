# Ingestion and lineage validation

DataHub is a metadata catalog: it records what datasets exist, where they
came from, who owns them, and how they relate. This page describes how to
ingest metadata into it in a way that stays trustworthy, and how to validate
that the catalog reflects reality. It complements the offline pattern in
this repository, which builds a dataset URN from bundled fixture metadata
using the Python standard library. A live DataHub deployment and
source-platform integrations are not validated by this repository, so prove
each step against the release you deploy.

## Identity first: URNs and naming

Every entity in DataHub is addressed by a URN that encodes its type, the
platform it belongs to, its name on that platform, and an environment such
as production or development. Ingestion that generates inconsistent URNs
creates duplicate catalog entries for the same table, and duplicates are the
most common way a catalog becomes untrustworthy: lineage attaches to one
copy, ownership to another, and search returns both. Decide the naming
convention before the first ingestion run. How are database, schema, and
table represented? Are names lower-cased? How are environments separated, and
does a development copy of a table deserve its own entry or none? Write the
convention down, encode it in ingestion configuration rather than in ad hoc
scripts, and test it against a small set of known datasets before running a
full crawl.

The offline URN pattern in this repository is useful precisely because URN
construction is deterministic and testable without a server. Extend that
idea: any transformation your ingestion applies to names should have a
fixture-based test, so a configuration change that would rename every entity
is caught in review instead of after a production crawl.

## Ingestion design

Prefer the maintained ingestion sources for each platform over hand-written
emitters, and pin their versions with the DataHub release they were tested
against. Run ingestion on a schedule that matches how fast the underlying
platform changes, from a job runner with its own identity and read-only
credentials scoped to metadata. Ingestion credentials that can read table
contents are usually broader than necessary; cataloguing needs schema and
statistics access, not row access, and the difference matters if the job or
its logs are compromised.

Treat ingestion configuration as code: version-controlled, reviewed, and
separated by environment. A configuration that points a development DataHub
at production sources, or the reverse, pollutes both. Use stateful ingestion
where supported so that entities deleted at the source can be soft-deleted in
the catalog instead of lingering as ghosts; then verify that behavior on a
disposable dataset, because stale-removal misconfiguration can also delete
entities that merely failed to be read in one run. A failed crawl should
never be interpreted as "everything was deleted."

## Lineage: asserted, parsed, and wrong

Lineage edges come from several places: platform-native information,
SQL parsing of query history, pipeline tooling, and manual assertion. Each
has a failure mode. SQL parsers misread dynamic SQL, temporary tables, and
cross-database references. Query-history lineage includes ad hoc analyst
queries that do not represent production flow. Manual edges go stale when
pipelines change. Validation therefore means sampling: pick datasets whose
upstream and downstream are known, and confirm the catalog graph matches.
Check a table produced by a scheduled job, a dashboard dataset, and a
dataset known to have been retired. If the graph shows a retired dataset
still feeding production, or misses the known producer of a critical table,
the ingestion configuration needs work before anyone should trust impact
analysis from the catalog.

Column-level lineage deserves extra skepticism. It is valuable when correct
and misleading when a parser guesses. Confirm it on a transformation with a
known rename and a known dropped column before presenting it as evidence in
a change review.

## Ownership, glossary, and quality signals

A catalog entry without an owner is a dead end during an incident. Assign
ownership at ingestion time from a maintained mapping, or require it as part
of dataset registration, and report unowned entities as a data-quality
metric rather than discovering them during an outage. Business glossary terms
and tags follow the same rule: a small, governed vocabulary applied
consistently beats free-text tagging that fragments into near-duplicates.
Where data-quality assertions or freshness checks exist in other tools,
surface their results in the catalog so consumers see trust signals beside
the dataset, but keep the system of record for the checks themselves clear.

## Validation checklist and operations

After each ingestion change, verify: entity counts by platform move as
expected and not by orders of magnitude; a known dataset appears once, with
the expected URN, schema, and owner; a deleted test dataset is removed or
soft-deleted as designed; lineage for the sampled datasets is unchanged
unless the change intended otherwise; and search finds datasets by the names
users actually type. Monitor ingestion job duration and failure rate, and
alert on a source that stops updating, because a catalog that silently
freezes looks exactly like a stable estate. Back up the catalog's backing
stores and know the restore procedure; re-ingesting from sources can rebuild
much of the metadata, but manually curated ownership, glossary, and
documentation exist only in DataHub. Restrict who can edit metadata and who
can run ingestion, keep service credentials in a secret store, and record
the DataHub and ingestion versions with every significant change. The catalog
is only as useful as the trust users place in it, and that trust is earned
by exactly this kind of routine verification.
