# Build and Test Summary — TPC-H Silver Lineage (`20261202-tpch-silver-lineage`)

- Unit tests 110 passed; ruff, black, flake8, bandit pass.
- The pattern (window dedup, stream MERGE without cache) checked in the platform's runtime image by `scripts/verify/openlineage-streaming-lineage.sh` (opensource-lakehouse-infra).
- uat: `default-uat-tpch_medallion` 3.1 minutes; all 8 silver tables list `tpch_<entity>_db_brz` as input and every column from bronze (`DIRECT/IDENTITY`).
- Production: `default-main-tpch_medallion` (18:58); the audit product's gold tables show every production silver table with its bronze table and every column with its bronze column (user confirmed).
- Not covered: the bronze job builds its DataFrame from generated rows, so it has no upstream (follow-up).
