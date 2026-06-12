import pandas as pd
from datetime import datetime
import os

def save_to_excel(df):
    os.makedirs("output", exist_ok=True)
    today = datetime.today().strftime("%Y-%m-%d")
    filename = f"output/top_tracks_{today}.xlsx"
    with pd.ExcelWriter(filename, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Top Tracks", index=False)
    return filename
