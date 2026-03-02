# Web Scraper (BeautifulSoup)

This is a small, school-friendly Python project that scrapes a webpage using `requests` and `BeautifulSoup`.

Files:
- `scraper.py`: Simple CLI scraper that extracts the page title, meta description, headings (h1-h3), links, and images and writes JSON.
- `requirements.txt`: Required Python packages.

Quick setup (bash):

```bash
# create a virtual environment if you like
python -m venv .venv           # optional, creates .venv folder
source .venv/bin/activate      # Linux/macOS
# or .venv\Scripts\activate   # Windows PowerShell/CMD

# install dependencies
python -m pip install -r requirements.txt

# run the scraper (defaults to https://www.uniminuto.edu/)
python scraper.py

# specify a URL and/or output file
python scraper.py "https://www.uniminuto.edu/" -o uniminuto.json
```

Notes:
- The script is intentionally simple so you can read and extend it for class assignments.
- If you want me to run the scraper and save an example `output.json`, tell me and I'll run it now and attach the result.
