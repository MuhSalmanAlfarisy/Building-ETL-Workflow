# tests/test_extract.py
import unittest
from unittest.mock import patch, MagicMock
from utils.extract import fetch_data_from_url, extract_fashion_data

class TestExtractFunctions(unittest.TestCase):

    @patch('utils.extract.requests.get')
    def test_fetch_data_from_url_success(self, mock_get):
        """Test successful fetch from URL."""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.content = b'HTML Content'
        mock_get.return_value = mock_response
        result = fetch_data_from_url("http://example.com")
        self.assertEqual(result, b'HTML Content')

    @patch('utils.extract.requests.get')
    def test_fetch_data_from_url_failure(self, mock_get):
        """Test fetch from URL failure (non-200 status)."""
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response
        result = fetch_data_from_url("http://example.com")
        self.assertIsNone(result)

    def test_extract_fashion_data(self):
        """Test extracting data from a product card."""
        product_card = MagicMock()
        product_card.find.return_value = MagicMock(text="Test Product")
        fashion_data = extract_fashion_data(product_card)
        self.assertIsNotNone(fashion_data)
        self.assertEqual(fashion_data['Title'], 'Test Product')

if __name__ == "__main__":
    unittest.main()
