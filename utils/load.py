# utils/load.py

import pandas as pd
import psycopg2

def load_data_to_csv(data, file_name='fashion_data.csv'):
    """Load data to CSV."""
    if not data:
        print("No data available to save to CSV.")
        return

    df = pd.DataFrame(data)
    # Convert columns to appropriate types
    df['Price'] = df['Price'].astype('float64')
    df['Rating'] = df['Rating'].astype('float64', errors='ignore')
    df['Colors'] = df['Colors'].astype('int')
    df['Size'] = df['Size'].astype('object')
    df['Gender'] = df['Gender'].astype('object')
    df['Timestamp'] = pd.to_datetime(df['Timestamp'])

    # Save to CSV
    df.to_csv(file_name, index=False)
    print(f"Data successfully saved to {file_name}")

def load_data_to_csv_and_postgresql(data, file_name='fashion_data.csv', db_params=None):
    """Load data to both CSV and PostgreSQL database."""
    if not data:
        print("No data available to save.")
        return

    df = pd.DataFrame(data)

    # Save to CSV file
    load_data_to_csv(data, file_name)

    # PostgreSQL - Save Data
    try:
        # Check if db_params is provided, else use default
        if not db_params:
            db_params = {
                "dbname": "fashion_db",   
                "user": "postgres",       
                "password": "postgres",   
                "host": "localhost"       
            }

        # Connect to PostgreSQL
        conn = psycopg2.connect(**db_params)

        # Create a cursor object
        cursor = conn.cursor()

        # Create table if not exists
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS fashion_data (
            Title TEXT,
            Price REAL,
            Rating REAL,
            Colors INTEGER,
            Size TEXT,
            Gender TEXT,
            Timestamp TIMESTAMP
        );
        """)

        # Insert data into table
        for index, row in df.iterrows():
            cursor.execute("""
            INSERT INTO fashion_data (Title, Price, Rating, Colors, Size, Gender, Timestamp)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (Title, Timestamp) DO NOTHING;  -- Prevent duplicate entries
            """, (row['Title'], row['Price'], row['Rating'], row['Colors'], row['Size'], row['Gender'], row['Timestamp']))

        # Commit changes
        conn.commit()
        print("Data successfully saved to PostgreSQL!")

    except Exception as e:
        print(f"Error saving to PostgreSQL: {e}")

    finally:
        # Close the connection
        if conn:
            cursor.close()
            conn.close()
