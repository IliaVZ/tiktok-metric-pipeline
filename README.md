# A Python-based ETL (Extract, Transform, Load) pipeline designed to aggregate TiktTok user profile data.

`scrape_tiktok()` function takes a string variable as a parameter. It expects a link of type `"https://www.tiktok.com/@sample_user1234567"`.

### Features
* **Direct JSON Extraction:** Parses the `__UNIVERSAL_DATA_FOR_REHYDRATION__` script tag to access raw metrics without rendering the full UI.
* **Efficiency:** Uses the `requests` library for minimal resource consumption compared to headless browsers.

It then prints respective numbers for followers, followings, likes, # of videos. This data is written into a `stats.csv` file alongside a timestamp (commented out by default).

---

### Project Structure
* `scraper.py`: The core script for fetching and parsing data.
* `stats.csv`: The output dataset (generated automatically upon first run).