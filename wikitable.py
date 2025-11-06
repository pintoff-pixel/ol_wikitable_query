import requests
from bs4 import BeautifulSoup
import sys

# ✅ Set URL
url = "https://en.wikipedia.org/wiki/List_of_Web_archiving_initiatives"

# ✅ Get Search Keyword from Command Line
if len(sys.argv) < 2:
    print("Usage: python wikitable.py \"search keyword\"")
    sys.exit(1)

search_keyword = sys.argv[1]  # The search term passed via command line

# ✅ Fetch and Parse HTML (added User-Agent header)
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/123.0 Safari/537.36"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.content, "html.parser")
tables = soup.find_all("table", {"class": "wikitable"})

matches = []

# ✅ Search Through Tables
for table in tables:
    rows = table.find_all("tr")
    for row in rows:
        cols = row.find_all(["td", "th"])
        text = [col.get_text(strip=True) for col in cols]
        if any(search_keyword.lower() in cell.lower() for cell in text):
            matches.append(text)

# ✅ Output Matches
if matches:
    print(f"\n🔍 Matching containing: \"{search_keyword}\"\n")
    for match in matches:
        print(match)
else:
    print(f"\n❌ Not found containing: \"{search_keyword}\"")
