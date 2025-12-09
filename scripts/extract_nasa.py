# extract_nasa.py

import json
from pathlib import Path
from datetime import datetime
import requests
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()
API_KEY = os.getenv("NASA_API_KEY")  # make sure your .env has NASA_API_KEY=your_key_here

# Define directories
RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
IMG_DIR = Path(__file__).resolve().parents[1] / "data" / "images"
RAW_DIR.mkdir(parents=True, exist_ok=True)
IMG_DIR.mkdir(parents=True, exist_ok=True)

def extract_nasa_data(date=None):
    if not API_KEY:
        raise ValueError("NASA API key not found. Please set NASA_API_KEY in .env file.")

    url = "https://api.nasa.gov/planetary/apod"
    params = {"api_key": API_KEY}
    if date:
        params["date"] = date

    resp = requests.get(url, params=params)
    resp.raise_for_status()
    data = resp.json()

    # Save JSON
    json_filename = RAW_DIR / f"nasa_apod_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    json_filename.write_text(json.dumps(data, indent=2))
    print(f"JSON saved to {json_filename}")

    # Save image if media_type is 'image'
    if data.get("media_type") == "image":
        img_url = data.get("url") or data.get("hdurl")
        if img_url:
            img_resp = requests.get(img_url)
            img_resp.raise_for_status()
            ext = img_url.split(".")[-1]  # get file extension from URL
            img_filename = IMG_DIR / f"nasa_apod_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{ext}"
            img_filename.write_bytes(img_resp.content)
            print(f"Image saved to {img_filename}")
    else:
        print("Today's APOD is not an image, no image saved.")

    return data

if __name__ == "__main__":
    extract_nasa_data()
