import pandas as pd
def transform_tracks(raw_tracks):
    cleaned = []
    for rank, track in enumerate(raw_tracks, 1):
        cleaned.append({
            "rank": rank,
            "track": track["name"].strip().title(),
            "artist": track["artist"]["name"].strip(),
            "duration_sec": int(track["duration"]),
            "playcount": int(track["playcount"]),
            "listeners": int(track["listeners"]),
            "image_url": track["image"][2]["#text"],
        })

    df = pd.DataFrame(cleaned)
    df["plays_per_listener"] = (df["playcount"] / df["listeners"]).round(2)
    df["duration"] = df["duration_sec"].apply(
        lambda s: f"{s // 60}:{s % 60:02d}"
    )
    df = df.drop(columns=["duration_sec"])
    return df
