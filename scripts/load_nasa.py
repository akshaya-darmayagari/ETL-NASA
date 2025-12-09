# load_nasa_to_supabase.py

import os
import time
import pandas as pd
from supabase import create_client
from dotenv import load_dotenv

# Initialize Supabase
load_dotenv()
supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

def load_nasa_to_supabase():
    csv_path = "../data/staged/nasa_apod_cleaned.csv"
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Missing file: {csv_path}")

    df = pd.read_csv(csv_path)

    batch_size = 20
    for i in range(0, len(df), batch_size):
        batch = df.iloc[i:i+batch_size].where(pd.notnull(df), None).to_dict("records")

        # Build values string for SQL insert
        values = [
            f"('{r.get('date')}', "
            f"'{r.get('title','').replace('\'','\'\'')}', "
            f"'{r.get('explanation','').replace('\'','\'\'')}', "
            f"'{r.get('media_type','')}', "
            f"'{r.get('image_url','')}')"
            for r in batch
        ]

        insert_sql = (
            "INSERT INTO nasa_apod(date, title, explanation, media_type, image_url) "
            f"VALUES {','.join(values)};"
        )

        # Execute SQL in Supabase
        supabase.rpc("execute_sql", {"query": insert_sql}).execute()
        print(f"Inserted rows {i+1} ---- {min(i+batch_size, len(df))}")
        time.sleep(0.5)

    print("Finished loading NASA APOD data")

if __name__ == "__main__":
    load_nasa_to_supabase()
