# Requirements — TPC-H Semantic Model (`20261130-tpch-semantic-model`)

Paired with the platform intent `20261130-metabase-semantic-model`: its FR-3 is the contract and its FR-5 this model. User decisions:
- "the model should be the star schema with all tables, correct descriptions and typical metrics";
- the `mv_tpch_*` views are acceleration only.

- **TR-1:** `semantic_models/tpch/tpch.yml` (an Apache Ossie document since 2026-12-03, TR-8; contract v1 before) models all eight silver tables of `tpch`:
  - **facts:** line items and orders;
  - **dimensions:** customers, parts, suppliers, part suppliers, nations, regions.
  - Each table has its grain (`ai_context.instructions`), `primary_key` and synonyms (`ai_context.synonyms`). All keys were checked unique in uat, including the composite ones: line items `(l_orderkey, l_linenumber)`, part suppliers `(ps_partkey, ps_suppkey)`.
- **TR-2:** Every column has a display name and a business description; code values are explained as they appear in the data (checked 2026-11-30). Coded columns list their codes in `ai_context.instructions` (return flag, line status, order status). Business terms carry `ai_context.synonyms`.
- **TR-3:** Ten `relationships` are the only join paths, each many-to-one:
  - line items → orders, parts, suppliers, and part suppliers (composite);
  - orders → customers;
  - customers and suppliers → nations;
  - part suppliers → parts and suppliers;
  - nations → regions.

  Every line item has its part-supplier row in uat. The BI tool gets the single-column ones; the agent gets all of them.
- **TR-4:** Every field has an Ossie `datatype` (Integer, Decimal, String, Date, DateTime); keys, names, categories and dates are dimensions; amounts and quantities default to `sum`, rates to `avg`. Comments, addresses and phones are in the field group "Details"; `scale_factor` is hidden; `bronze_ingestion_timestamp` is "Loaded at", in "Details", not a time dimension. (Metabase semantic types such as currency or percentage aren't in the Ossie core spec and are no longer in the model.)
- **TR-5:** 20 typical metrics, dataset-scoped (filters written as `CASE WHEN`), with synonyms for the common business words and a desired direction where one is obvious:
  - **sales:** revenue, gross sales, charge with tax, discount amount, quantity, average discount, average unit price, line items, returned revenue, late line items;
  - **orders:** orders, order value, average order value, ordering customers, urgent orders;
  - **supply:** inventory value, available quantity, average supply cost;
  - **customers:** customers, customer balance.
- **TR-6:** Eight verified queries (question and StarRocks SQL, in the root `ai_context.examples`), all run against uat on 2026-11-30:
  - revenue by region and year;
  - top customers;
  - TPC-H Q1 pricing summary;
  - late line items by ship mode;
  - returned revenue by nation;
  - orders and average order value by priority;
  - inventory value by supplier nation;
  - order value by segment, which avoids line-item fan-out.

  They are the AI agent's examples and test set.
- **TR-7:** Tests check the file against the Ossie JSON schema (a pinned copy) and the platform's validator once it exists. A repository test checks the file names only silver tables and columns of the tpch subproject. The README documents `semantic_models/`.
- **TR-8 (2026-12-03):** The model is an [Apache Ossie](https://github.com/apache/ossie) document, version `0.3.0.dev0`. User decisions:
  - **version** "0.3.0.dev0": the current spec, the flat document;
  - **sources** "production source, platform rewrites": dataset sources and example SQL name `lakehouse.default_lh.<table>`; the platform rewrites that prefix to each environment's catalog and namespace when it deploys the model;
  - **extras** "standard only": core spec only, no `nonportable_extensions`. What Ossie can't express is dropped: table roles (kept in the grain instruction), table display names, Metabase semantic types.

  It passes the Ossie validator (`validation/validate.py`, apache/ossie `43b84be`). The paired platform intent consumes Ossie instead of contract v1.
