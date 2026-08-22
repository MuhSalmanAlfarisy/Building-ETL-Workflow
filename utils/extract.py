# utils/extract.py

import requests
from bs4 import BeautifulSoup
import re
from datetime import datetime

# Constants
USD_TO_IDR = 16000
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36"
    )
}

def fetch_data_from_url(url):
    """Fetch HTML content from URL using requests."""
    try:
        response = requests.get(url, headers=HEADERS)
        if response.status_code == 200:
            print(f"Successfully fetched content from {url}")
            return response.content
        else:
            print(f"Error fetching URL: {url}, Status code: {response.status_code}")
            return None
    except Exception as e:
        print(f"Exception when fetching URL: {url}, Error: {e}")
        return None

def extract_fashion_data(product_card):
    """Extract fashion data from product card element."""
    try:
        # Extract product title
        product_title_elem = product_card.find('h3', class_='product-title')
        product_title = product_title_elem.text.strip() if product_title_elem else "Unknown Product"
        
        if product_title == "Unknown Product":
            return None

        # Extract product price
        price_element = product_card.find('div', class_='price-container') or \
                        product_card.find('span', class_='price') or \
                        product_card.find('span', class_='price_color')
        price_in_rupiah = 0.0
        if price_element:
            price_text = price_element.text.strip()
            if "Price Unavailable" in price_text:
                return None
            price_in_rupiah = parse_price(price_text)

        # Extract product rating
        rating = extract_rating(product_card)

        # Extract number of colors available
        colors = extract_colors(product_card)

        # Extract product size
        size = extract_size(product_card)

        # Extract product gender
        gender = extract_gender(product_card)

        # Get timestamp
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        return {
            "Title": product_title,
            "Price": price_in_rupiah,
            "Rating": rating,
            "Colors": colors,
            "Size": size,
            "Gender": gender,
            "Timestamp": timestamp,
        }
    except Exception as e:
        print(f"Error extracting product data: {e}")
        return None

def parse_price(price_text):
    """Parse price text into price in Rupiah."""
    try:
        if 'Rp' in price_text or 'rp' in price_text.lower():
            price_str = ''.join(filter(str.isdigit, price_text))
            return float(price_str)
        elif '$' in price_text:
            price_str = price_text.replace('$', '').replace(',', '').strip()
            return float(price_str) * USD_TO_IDR
        else:
            number_match = re.search(r'[\d,.]+', price_text)
            if number_match:
                price_str = number_match.group().replace(',', '').strip()
                return float(price_str)
    except (ValueError, TypeError) as e:
        print(f"Error parsing price '{price_text}': {e}")
        return 0.0

# Additional extraction functions for rating, colors, size, and gender
def extract_rating(product_card):
    """Extract product rating."""
    rating = product_card.find('p', string=re.compile(r"Rating:.*"))
    if rating:
        rating_text = rating.text.strip()
        rating_value = re.search(r'⭐\s*(\d+(\.\d+)?)', rating_text)
        return float(rating_value.group(1)) if rating_value else None
    return None

def extract_colors(product_card):
    """Extract number of colors available."""
    colors = product_card.find('p', string=re.compile(r".*Colors"))
    if colors:
        colors_text = colors.text.strip()
        color_count = re.search(r'(\d+)\s*Colors?', colors_text)
        return int(color_count.group(1)) if color_count else 0
    return 0

def extract_size(product_card):
    """Extract product size."""
    size = product_card.find('p', string=re.compile(r"Size:.*"))
    if size:
        size_text = size.text.strip()
        size_value = re.search(r'Size:\s*(\w+)', size_text)
        return size_value.group(1) if size_value else "Unknown Size"
    return "Unknown Size"

def extract_gender(product_card):
    """Extract product gender."""
    gender = product_card.find('p', string=re.compile(r"Gender:.*"))
    if gender:
        gender_text = gender.text.strip()
        gender_value = re.search(r'Gender:\s*(\w+)', gender_text)
        return gender_value.group(1) if gender_value else "Unknown Gender"
    return "Unknown Gender"
