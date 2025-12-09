# transform_nasa.py

import json
import pandas as pd
import glob
import os
def transform_nasa_data():
    os.makedirs("../data/staged", exist_ok=True)

    # Get latest raw JSON file
    latest_file = sorted(glob.glob("../data/raw/nasa_apod_*.json"))[-1]

    with open(latest_file, "r") as f:
        data = json.load(f)

    # If single dict, wrap in list
    if isinstance(data, dict):
        data_list = [data]
    else:
        data_list = data

    # Build DataFrame matching table
    df = pd.DataFrame({
        "date": [item.get("date") for item in data_list],
        "title": [item.get("title") for item in data_list],
        "explanation": [item.get("explanation") for item in data_list],
        "media_type": [item.get("media_type") for item in data_list],
        "image_url": [item.get("url") if item.get("media_type")=="image" else "" for item in data_list]
    })

    # Save CSV
    output_path = "../data/staged/nasa_apod_cleaned.csv"
    df.to_csv(output_path, index=False)
    print(f"Transformed {len(df)} NASA APOD records and saved to {output_path}")

    return df

if __name__ == "__main__":
    transform_nasa_data()
