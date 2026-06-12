# 🎵 Music Charts ETL Pipeline & Dashboard

An automated data pipeline that extracts live global music chart data from the Last.fm API, transforms and cleans it with Python, and visualizes it in a Power BI dashboard.

![Dashboard](dashboard.png)



## 📌 What This Project Does

Every time the pipeline runs, it:
1. **Extracts** live top 25 tracks from the Last.fm API
2. **Transforms** the raw data — cleans types, calculates engagement metrics, formats durations
3. **Loads** the clean data into an Excel file
4. The Excel file feeds a **Power BI dashboard** with 4 visuals

This follows the standard **ETL (Extract → Transform → Load)** pattern used in real data engineering workflows.



## 📊 Dashboard

The Power BI dashboard includes:
- **Top 10 Most Played Tracks** — ranked bar chart by play count
- **Most Replayed Artists** — average plays per listener (fan engagement metric)
- **Total Listeners** — headline KPI card (39M+)
- **Total Plays** — headline KPI card (862M+)


## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.14 | Core pipeline language |
| Pandas | Data transformation |
| Requests | API calls |
| OpenPyXL | Excel file generation |
| Power BI Desktop | Dashboard & visualization |
| Last.fm API | Live music chart data source |



## 📁 Project Structure

```
spotify-pipeline/
│
├── pipeline.py        # Main entry point — runs the full ETL
├── extract.py         # Fetches data from Last.fm API
├── transform.py       # Cleans and transforms raw JSON into a DataFrame
├── load.py            # Saves clean data to Excel
├── .env               # API keys (not committed)
├── .gitignore
└── output/            # Generated Excel files (not committed)
```


## 🚀 How to Run

**1. Clone the repo**
```bash
git clone https://github.com/ulkarchbnv/spotify-pipeline.git
cd spotify-pipeline
```

**2. Create a virtual environment**
```bash
python -m venv venv
venv\Scripts\activate      # Windows
```

**3. Install dependencies**
```bash
pip install requests pandas openpyxl python-dotenv
```

**4. Set up your API key**

Create a `.env` file in the root folder:
```
LASTFM_API_KEY=your_api_key_here
```
Get a free API key at: https://www.last.fm/api/account/create

**5. Run the pipeline**
```bash
python pipeline.py
```

The clean Excel file will appear in the `output/` folder. Open it in Power BI to refresh the dashboard.



## 💡 Key Concepts Demonstrated

- **ETL pipeline architecture** — separation of extract, transform, load responsibilities
- **API integration** — authenticated HTTP requests, JSON parsing
- **Data cleaning** — type conversion, string normalization, calculated columns
- **Secret management** — API keys stored in `.env`, excluded from version control
- **Data visualization** — KPI cards, ranked bar charts, engagement metrics in Power BI



## 📈 Sample Insights (June 2026)

- **Billie Jean** by Michael Jackson leads with 28M plays despite being a classic
- **BTS** has by far the highest plays-per-listener ratio — most loyal fanbase in the charts
- **862M total plays** across 25 charting tracks in the dataset
