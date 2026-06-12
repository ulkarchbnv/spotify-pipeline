import requests
import os
from dotenv import load_dotenv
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
        print("Data recieved")
        return response.json()
    else:
        print(f"Error: {response.status_code}")
        return None
raw_data = get_top_tracks()
if raw_data:
    raw_tracks = raw_data["tracks"]["track"]
    df = transform_tracks(raw_tracks)

    print("\n Clean data:\n")
    print(df[["rank", "track", "artist", "playcount", "listeners", "plays_per_listener", "duration"]].to_string(index=False))

    save_to_excel(df)
