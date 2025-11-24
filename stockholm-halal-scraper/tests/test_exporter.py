import unittest
import pandas as pd
from src.exporter import Exporter

class TestExporter(unittest.TestCase):

    def setUp(self):
        self.exporter = Exporter()
        self.test_data = [
            {"name": "Restaurant A", "address": "Address A", "rating": 4.5},
            {"name": "Restaurant B", "address": "Address B", "rating": 4.0},
        ]
        self.test_csv_file = 'test_output.csv'

    def test_export_to_csv(self):
        self.exporter.export_to_csv(self.test_data, self.test_csv_file)
        df = pd.read_csv(self.test_csv_file)
        self.assertEqual(len(df), 2)
        self.assertEqual(list(df.columns), ["name", "address", "rating"])
        self.assertEqual(df.iloc[0]['name'], "Restaurant A")
        self.assertEqual(df.iloc[1]['name'], "Restaurant B")

    def tearDown(self):
        import os
        if os.path.exists(self.test_csv_file):
            os.remove(self.test_csv_file)

if __name__ == '__main__':
    unittest.main()