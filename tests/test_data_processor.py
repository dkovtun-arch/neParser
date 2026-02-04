import unittest

import pandas as pd

from src.data_processor import process_data


class TestDataProcessor(unittest.TestCase):
    def test_process_data_basic(self):
        # Minimal set of source data
        data = {
            "Name": ["John Doe"],
            "Department": ["IT"],
            "Position": ["Developer"],
            "Start Date": ["01.01.2022"],
        }
        df = pd.DataFrame(data)
        destination_columns = [
            "first_name",
            "last_name",
            "department",
            "position",
            "hired_on",
        ]
        result = process_data(df, destination_columns)
        self.assertEqual(result.loc[0, "first_name"], "John")
        self.assertEqual(result.loc[0, "last_name"], "Doe")
        self.assertEqual(result.loc[0, "department"], "IT")
        self.assertEqual(result.loc[0, "position"], "Developer")
        self.assertEqual(result.loc[0, "hired_on"], "01.01.2022")

    def test_missing_name_column(self):
        data = {"Department": ["HR"]}
        df = pd.DataFrame(data)
        destination_columns = ["first_name", "last_name", "department"]
        result = process_data(df, destination_columns)
        self.assertIsNone(result.loc[0, "first_name"])
        self.assertIsNone(result.loc[0, "last_name"])
        self.assertEqual(result.loc[0, "department"], "HR")

    def test_empty_dataframe(self):
        df = pd.DataFrame()
        destination_columns = ["first_name", "last_name"]
        result = process_data(df, destination_columns)
        self.assertTrue(result.empty)

    def test_partial_data(self):
        data = {
            "Name": ["Jane"],
            "Department": ["Sales"],
        }
        df = pd.DataFrame(data)
        destination_columns = ["first_name", "last_name", "department"]
        result = process_data(df, destination_columns)
        self.assertEqual(result.loc[0, "first_name"], "Jane")
        self.assertIsNone(result.loc[0, "last_name"])
        self.assertEqual(result.loc[0, "department"], "Sales")


if __name__ == "__main__":
    unittest.main()
