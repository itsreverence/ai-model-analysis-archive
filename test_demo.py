"""Exercise the demo and local input path without touching personal exports."""
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import pandas as pd

import data_preparation as prep
import visualizations as charts


class ArchiveTest(unittest.TestCase):
    def setUp(self):
        sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(sandbox.cleanup)
        root = Path(sandbox.name)
        self.raw = root / "raw" / "data.csv"
        self.outputs = root / "outputs"
        shutil.copy(Path(__file__).parent / "data/demo.csv", root / "demo.csv")
        self.enterContext(patch.object(prep, "DATA_DIR", root))
        self.enterContext(patch.object(prep, "LOCAL_CSV", self.raw))
        self.enterContext(patch.object(charts, "CHART_OUTPUT_DIR", self.outputs))

    def test_demo(self):
        data = prep.prepare_data()
        self.assertEqual(data.shape[0], 24)
        self.assertEqual(data.creator_name.nunique(), 4)
        self.assertTrue(data.id.is_unique)
        self.assertEqual(len(charts.create_visualizations(data)), 3)
        self.assertEqual(len(list(self.outputs.glob("*.html"))), 3)

    def test_local_override(self):
        rows = pd.read_csv(prep.DATA_DIR / "demo.csv").head(5)
        rows.loc[1, "pricing/price_1m_output_tokens"] = 0
        rows.loc[2, "median_output_tokens_per_second"] = -1
        rows.loc[3, "name"] = None
        rows.loc[4, "median_time_to_first_token_seconds"] = 0
        self.raw.parent.mkdir()
        pd.concat([rows, rows.head(1)]).to_csv(self.raw, index=False)
        data = prep.prepare_data()
        self.assertEqual(data.id.tolist(), rows.id.iloc[[0, 4]].tolist())
        self.assertTrue(pd.isna(data.iloc[-1].median_time_to_first_token_seconds))
