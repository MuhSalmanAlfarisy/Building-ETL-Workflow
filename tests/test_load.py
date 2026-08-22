# tests/test_load.py
import unittest
from unittest.mock import patch, MagicMock
from utils.load import load_data_to_csv_and_postgresql

class TestLoadFunctions(unittest.TestCase):

    @patch('utils.load.psycopg2.connect')
    @patch('utils.load.pd.DataFrame.to_csv')
    def test_load_data_to_csv_and_postgresql(self, mock_to_csv, mock_connect):
        """Test saving to CSV and PostgreSQL."""
        data = [{
            "Title": "Test Product",
            "Price": 100000,
            "Rating": 4.5,
            "Colors": 3,
            "Size": "M",
            "Gender": "Unisex",
            "Timestamp": "2025-05-08 20:00:00"
        }]
        
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        load_data_to_csv_and_postgresql(data, db_params={
            "dbname": "fashion_db",
            "user": "postgres",
            "password": "postgres",
            "host": "localhost"
        })
        
        # Check if the to_csv method was called to save CSV
        mock_to_csv.assert_called_once()
        
        # Check if the database connection was established
        mock_connect.assert_called_once()

        # Ensure that execute was called to insert data
        mock_cursor.execute.assert_called()  # Ensure data was attempted to be inserted

        # Ensure commit was called after insertion
        mock_conn.commit.assert_called_once()

    @patch('utils.load.psycopg2.connect')
    def test_load_data_to_postgresql_empty(self, mock_connect):
        """Test saving empty data to PostgreSQL."""
        data = []
        load_data_to_csv_and_postgresql(data, db_params={
            "dbname": "fashion_db",
            "user": "postgres",
            "password": "postgres",
            "host": "localhost"
        })
        mock_connect.assert_not_called()  # Ensure no database operation happens with empty data

if __name__ == "__main__":
    unittest.main()
