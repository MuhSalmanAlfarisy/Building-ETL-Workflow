# utils/transform.py

import numpy as np

def transform_data(data):
    """Transform and clean the extracted data."""
    # Sort the data by timestamp or product index
    data = sorted(data, key=lambda x: x.get('Timestamp'))  # Assuming Timestamp or index can define the order

    # Filter out unknown products or those with a price of 0
    data = [item for item in data if item['Title'] != "Unknown Product" and item['Price'] > 0]

    # Remove duplicates
    data = [dict(t) for t in {tuple(d.items()) for d in data}]

    for item in data:
        item['Rating'] = float(item['Rating']) if item['Rating'] is not np.nan else np.nan
        item['Colors'] = int(item['Colors'])
        item['Size'] = str(item['Size']).replace("Size: ", "")
        item['Gender'] = str(item['Gender']).replace("Gender: ", "")

    return data
