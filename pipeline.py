import os
from dotenv import load_dotenv
import requests
from transform import transform_tracks
from load import save_to_excel

load_dotenv()
API_KEY = os.getenv("LASTFM_API_KEY")

def get_top_tracks(limit=10):
    url = "http://ws.audioscrobbler.com/2.0/"
    params = {
        "method": "chart.getTopTracks",
        "api_key": API_KEY,
        "format": "json",
        "limit": limit
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"API Error: {response.status_code}")
        return None

def run_pipeline():
    # EXTRACT
    print("Step 1: Extracting data from Last.fm")
    raw_data = get_top_tracks(limit=25)
    if not raw_data:
        print("Pipeline stopped — no data received.")
        return

    # TRANSFORM
    print("Step 2: Transforming data")
    df = transform_tracks(raw_data["tracks"]["track"])

    # LOAD
    print("Step 3: Loading to Excel")
    filepath = save_to_excel(df)

    print(f"Pipeline complete! File saved: {filepath}")
    print(f"{len(df)} tracks processed.")

if __name__ == "__main__":
    run_pipeline()
