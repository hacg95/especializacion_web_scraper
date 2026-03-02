# Web Scraper (BeautifulSoup)

This is a small, school-friendly Python project that scrapes a webpage using `requests` and `BeautifulSoup`.

Files:
- `scraper.py`: Simple CLI scraper that extracts the page title, meta description, headings (h1-h3), links, and images and writes JSON.
- `requirements.txt`: Required Python packages.

Quick setup (bash):

```bash
python -m pip install -r "C:/Users/ACER/Harold/Uniminuto/4. Seguridad cloud/S7/Web Scrapping/web_scraper/requirements.txt"
# Run the scraper (defaults to https://www.uniminuto.edu/)
python "C:/Users/ACER/Harold/Uniminuto/4. Seguridad cloud/S7/Web Scrapping/web_scraper/scraper.py"
# Save to custom file
python "C:/Users/ACER/Harold/Uniminuto/4. Seguridad cloud/S7/Web Scrapping/web_scraper/scraper.py" "https://www.uniminuto.edu/" -o uniminuto.json
```

Notes:
- The script is intentionally simple so you can read and extend it for class assignments.
- If you want me to run the scraper and save an example `output.json`, tell me and I'll run it now and attach the result.
