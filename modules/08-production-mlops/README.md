# Module 8 — Production and MLOps

Module 4 resolved the entities of this graph once. This is the day after: records
keep arriving, every one of them a chance for that decision to have been wrong,
and the question is not which algorithm resolves better — it is **when you
recompute, how much of the graph, and how you would know**.

- Live session: 1.5h
- Prerequisites: the graph of module 4. Neo4j running, database `kgtp`.

## The problem

Rebuilding everything is the only policy that is correct by construction:
whatever the evidence says today is what the graph says today, with no
accumulated decision left to be wrong. On this graph that costs **thirteen
minutes for the person half alone**, and 95% of it is one step — comparing every
record with every candidate.

So you cannot have it whenever you want it, and the module is about what you do
instead.

## What the module builds, in order

1. **What a full rebuild costs here.** The pipeline of module 4, timed step by
   step against an empty database: 26 seconds to read 372,585 records in, 772 to
   decide which of them are the same person, 4 to group them, 10 to write the
   persons back. The clustering algorithm is not the cost. The comparing is.
2. **How you measure any of this.** There is no answer key on this graph, so the
   measurement moves to synthetic data where the entities are known by
   construction — calibrated to the one number that matters, the **38.8%** of
   same-name groups here that share an employer. Then precision, recall and F1,
   counted on pairs of records.
3. **Thirty days of arrivals.** Never rebuilding takes quality from 0.894 to
   0.528. Precision does not move; recall halves. The graph does not fill with
   wrong merges — it comes apart, ending with 597 persons where the key has 500.
4. **The last day is not the question.** One rebuild on day 29 and a rebuild
   every day end within 0.7 points of each other, and 18 points apart when the
   whole month is counted. Which settles what to measure.
5. **The other knob.** Not only *how often* but *how much*: a batch of 500
   records reaches 187 entities of 215,393, and 1,693 records have to be compared
   again instead of 372,585.
6. **What a record can do when it arrives** — it bridges two persons, it joins
   one, or it stands alone — and what a bridge looks like in this graph, where
   `Lisa Torres` and `Elsa Torres` are one person because a third record is
   spelled `Elisa`.
7. **And everything hanging off it.** Split a person and the companies it files
   for have to be dealt out again, which is where recomputing only part of the
   graph starts to need knowledge about *this* graph, written by hand.
8. **Watching without an answer key.** Two numbers the pipeline can compute about
   itself in one query a day: **CCER**, how often its two halves disagree, and
   **EWS**, how varied the evidence it is matching on. Both rise under
   degradation. A rebuild resets the first and does nothing to the second — which
   is a way of telling a corrupted graph from a degraded source, and the question
   this module ends on.

## Running it

The notebook reads the `kgtp` database over Bolt and needs nothing else running.
Connection details come from `NEO4J_URI`, `NEO4J_USER`, `NEO4J_PASSWORD` and
`NEO4J_DATABASE`, with the usual local defaults.

Everything on the real graph is read-only — the lesson never writes to it.

## What is measured here and what is transcribed

The numbers taken from this graph are computed in the cell that prints them, and
that cell is the one to argue with.

The quality numbers are not: thirty days of ingestion take longer than a cell
should, so the daily figures were recorded in advance and live in `data/`. Each
file says what it is, when it was measured and what it does not cover. Two of
them are transcribed from the research this module is built on rather than
measured here, and say so.
