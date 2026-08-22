# tests/test_transform.py
import unittest
from utils.transform import transform_data

class TestTransformFunctions(unittest.TestCase):

    def test_transform_data(self):
        """Test transforming the fashion data."""
        data = [
            {"Title": "Product 1", "Price": 100000, "Rating": 4.5, "Colors": 3, "Size": "M", "Gender": "Unisex", "Timestamp": "2023-05-01"},
            {"Title": "Unknown Product", "Price": 0, "Rating": None, "Colors": 0, "Size": "L", "Gender": "Male", "Timestamp": "2023-05-01"}
        ]
        
        transformed_data = transform_data(data)
        
        # Ensure that "Unknown Product" is removed
        self.assertEqual(len(transformed_data), 1)  
        self.assertEqual(transformed_data[0]['Title'], "Product 1")
        self.assertEqual(transformed_data[0]['Price'], 100000)

if __name__ == "__main__":
    unittest.main()
