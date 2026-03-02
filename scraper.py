#!/usr/bin/env python3
"""Simple web scraper using requests + BeautifulSoup.

Usage:
  python scraper.py [url] [-o output.json]

Defaults to scraping https://www.uniminuto.edu/ and writes `output.json`.
"""
import argparse
import json
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


def scrape(url: str) -> dict:
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    data = {"url": url}

    # Title
    data["title"] = soup.title.string.strip() if soup.title and soup.title.string else ""

    # Meta description (name or og:description)
    meta = soup.find("meta", attrs={"name": "description"}) or soup.find("meta", attrs={"property": "og:description"})
    data["meta_description"] = meta.get("content", "").strip() if meta else ""

    # Headings
    headings = {}
    for tag in ("h1", "h2", "h3"):
        headings[tag] = [h.get_text(strip=True) for h in soup.find_all(tag)]
    data["headings"] = headings

    # Links
    links = []
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        full = urljoin(url, href)
        links.append({"text": a.get_text(strip=True), "href": full})
    data["links"] = links

    # Images
    images = []
    for img in soup.find_all("img"):
        src = img.get("src") or ""
        full = urljoin(url, src)
        images.append({"alt": img.get("alt", ""), "src": full})
    data["images"] = images

    return data


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple web scraper using BeautifulSoup")
    parser.add_argument("url", nargs="?", default="https://www.uniminuto.edu/", help="URL to scrape")
    parser.add_argument("-o", "--output", default="output.json", help="Output JSON file")
    args = parser.parse_args()

    print(f"Scraping {args.url} ...")
    result = scrape(args.url)
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
