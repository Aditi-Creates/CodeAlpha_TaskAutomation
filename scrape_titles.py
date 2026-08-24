# scrape_titles.py
import requests
import re
import html
from datetime import datetime

# A few fixed pages to snapshot — swap these for whatever you track
URLS = [
    "https://www.cnbc.com",
    "https://finance.yahoo.com",
    "https://www.marketwatch.com",
]


def fetch_title(url):
    """Fetch a page and extract its <title> text. Returns None on failure."""
    try:
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
        response.raise_for_status()  # raises an error if status isn't 200 OK
    except requests.RequestException as e:
        print(f"Failed to fetch {url}: {e}")
        return None

    match = re.search(r"<title[^>]*>(.*?)</title>", response.text, re.IGNORECASE | re.DOTALL)
    if match:
        raw_title = match.group(1).strip()
        return html.unescape(raw_title)  # converts &amp; -> &, &quot; -> ", etc.
    else:
        print(f"No <title> tag found for {url} (page length: {len(response.text)} chars)")
        return None


def collect_titles(urls):
    """Loop through URLs, fetch each title, return list of (url, title) pairs."""
    results = []
    for url in urls:
        print(f"Fetching {url} ...")
        title = fetch_title(url)
        results.append((url, title))
    return results


def save_titles(results, filename="headlines_snapshot.txt"):
    """Write results to a timestamped text file."""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Headlines Snapshot — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 50 + "\n\n")
        for url, title in results:
            f.write(f"URL: {url}\n")
            f.write(f"Title: {title if title else 'Could not fetch'}\n\n")
    print(f"Saved to {filename}")


def main():
    results = collect_titles(URLS)
    save_titles(results)


if __name__ == "__main__":
    main()