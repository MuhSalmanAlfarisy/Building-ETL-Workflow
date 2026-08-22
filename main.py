import time
import logging
from utils.extract import fetch_data_from_url, extract_fashion_data  # Sesuaikan dengan fungsi yang benar
from utils.transform import transform_data
from utils.load import load_data_to_csv_and_postgresql
from bs4 import BeautifulSoup

# Set up logging
logging.basicConfig(level=logging.INFO)

def scrape_fashion_data(BASE_URL, start_page=1, end_page=50):
    """Scrape fashion data from multiple pages."""
    all_fashion_data = []

    for page in range(start_page, end_page + 1):
        url = BASE_URL if page == 1 else f"{BASE_URL}/page{page}"
        logging.info(f"Scraping page: {url}")
        content = fetch_data_from_url(url)

        if content:
            soup = BeautifulSoup(content, "html.parser")
            product_cards = soup.find_all('div', class_='collection-card')
            logging.info(f"Found {len(product_cards)} products on page {page}")

            for card in product_cards:
                fashion_item = extract_fashion_data(card)  # Mengambil data produk dari halaman
                if fashion_item:
                    all_fashion_data.append(fashion_item)

        time.sleep(2)  # Prevent blocking by adding a small delay

    return all_fashion_data

def main():
    """Main ETL process."""
    BASE_URL = 'https://fashion-studio.dicoding.dev/'  # First page URL

    # Step 1: Scrape fashion data
    logging.info("Starting to scrape fashion data...")
    all_fashion_data = scrape_fashion_data(BASE_URL)

    # Step 2: Transform the scraped data
    logging.info("Transforming data...")
    transformed_data = transform_data(all_fashion_data)

    # Step 3: Save the transformed data to CSV and PostgreSQL
    logging.info("Saving data to CSV and PostgreSQL...")
    db_params = {
        "dbname": "fashion_db",   
        "user": "postgres",       
        "password": "postgres",   
        "host": "localhost"       
    }
    load_data_to_csv_and_postgresql(transformed_data, db_params=db_params)

if __name__ == "__main__":
    main()
