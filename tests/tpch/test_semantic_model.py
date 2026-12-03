"""The TPC-H semantic model: an Apache Ossie document over the tpch silver tables only.

The schema is the pinned copy in ``semantic_models/ossie-schema.json``; the full Ossie validator (SQL and
reference checks) is run by hand, see the README. These tests check what the schema can't: that the model
names only this subproject's silver tables, keys and production sources.
"""

import json
import re
from pathlib import Path

import jsonschema
import pytest
import yaml
from silver_processing import MERGE_KEYS

ROOT = Path(__file__).resolve().parents[2]
MODEL = yaml.safe_load((ROOT / "semantic_models" / "tpch" / "tpch.yml").read_text())
SCHEMA = json.loads((ROOT / "semantic_models" / "ossie-schema.json").read_text())
PROD = yaml.safe_load((ROOT / "configs" / "prod.yml").read_text())
PREFIX = f"{PROD['catalog_name']}.{PROD['database_name']}"
DATASETS = {dataset["name"]: dataset for dataset in MODEL["datasets"]}
PLATFORM_COLUMNS = ("scale_factor", "bronze_ingestion_timestamp")


def fields(dataset: str) -> list:
    return [field["name"] for field in DATASETS[dataset]["fields"]]


def test_the_model_is_a_valid_ossie_document():
    jsonschema.Draft202012Validator(SCHEMA).validate(MODEL)
    assert MODEL["version"] == SCHEMA["properties"]["version"]["const"]


def test_one_dataset_per_silver_table_with_its_merge_key_and_production_source():
    assert set(DATASETS) == {f"tpch_{entity}" for entity in MERGE_KEYS}
    for entity, keys in MERGE_KEYS.items():
        dataset = DATASETS[f"tpch_{entity}"]
        assert dataset["source"] == f"{PREFIX}.tpch_{entity}"
        assert tuple(dataset["primary_key"]) == keys


def test_fields_are_plain_columns_described_once():
    for name, dataset in DATASETS.items():
        assert len(set(fields(name))) == len(fields(name)), name
        for field in dataset["fields"]:
            assert field["expression"] == {"sql": field["name"]}, (name, field["name"])
            assert field.get("display_name") and field.get("description") and field.get("datatype"), (name, field["name"])
        assert fields(name)[-2:] == list(PLATFORM_COLUMNS), name


def test_fields_match_the_generated_columns():
    duckdb = pytest.importorskip("duckdb")
    with duckdb.connect() as connection:
        connection.execute("CALL dbgen(sf=0)")
        for entity in MERGE_KEYS:
            columns = [row[0] for row in connection.execute(f"DESCRIBE {entity}").fetchall()]
            assert sorted(fields(f"tpch_{entity}")) == sorted(columns + list(PLATFORM_COLUMNS)), entity


def test_relationships_join_declared_fields_many_to_one():
    for relationship in MODEL["relationships"]:
        assert relationship["cardinality"] == "ManyToOne"
        assert set(relationship["from_columns"]) <= set(fields(relationship["from"])), relationship["name"]
        assert relationship["to_columns"] == list(DATASETS[relationship["to"]]["primary_key"]), relationship["name"]


def test_metrics_are_unique_and_grouped():
    metrics = [metric for dataset in DATASETS.values() for metric in dataset.get("metrics", [])]
    assert len(metrics) == 20
    assert len({metric["name"] for metric in metrics}) == len(metrics)
    for metric in metrics:
        assert metric["extended_metadata"]["group_labels"], metric["name"]


def test_example_sql_reads_only_the_models_production_tables():
    examples = MODEL["ai_context"]["examples"]
    assert len(examples) == 8
    for example in examples:
        tables = re.findall(r"(?:FROM|JOIN)\s+(\S+)", example)
        assert tables and all(table in {dataset["source"] for dataset in DATASETS.values()} for table in tables), example
