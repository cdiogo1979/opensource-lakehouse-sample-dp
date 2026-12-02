# Requirements — TPC-H Silver Lineage (`20261202-tpch-silver-lineage`)

From the paired audit intent `20261202-spark-lineage-audit` (user decisions, 2026-12-02): Spark jobs stay DataFrames (no collect, no RDDs), and loads don't count rows ("for elt jobs dont care about number of rows read and written , wither they are part of spark metrics/table hostory or they should not be calculated").

## FR-1
The `tpch` silver job (`silver/silver_processing.py`) merges each micro-batch in one pass: no `count()`, no `persist()`. The summary logs micro-batches only.

## FR-2
With the platform's OpenLineage extension, each silver write records its bronze table as input with column lineage (a cached micro-batch would hide the bronze table from the event's inputs).

## Out of scope
The `tpch` bronze job builds its DataFrame from generated rows (`createDataFrame` from pandas), so it has no upstream dataset; a follow-up if wanted.
