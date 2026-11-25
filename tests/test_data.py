"""Smoke test: the dataset is in place and has the expected shape."""

import csv

from bgg_recommender.data import DATA_PATH


def test_dataset_exists_with_500_games():
    assert DATA_PATH.exists()
    with DATA_PATH.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 500
    assert any(col.startswith("type_") for col in rows[0])
    assert any(col.startswith("cat_") for col in rows[0])
