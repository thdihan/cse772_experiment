# Fetch privacy policy for any google app
# Author: Tanvir Hossain Dihan

import re

import requests
from bs4 import BeautifulSoup
from google_play_scraper import app

app_id = "com.ludo.king"
output_file = f"{app_id}_privacy_policy.txt"

# 1. Get the privacy policy URL from Google Play
details = app(app_id, lang="en", country="us")
policy_url = details.get("privacyPolicy")

if not policy_url:
    raise ValueError(f"No privacy policy URL found for {app_id}")

print("Fetching:", policy_url)

# 2. Download the privacy policy webpage
headers = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
        " (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
}
response = requests.get(policy_url, headers=headers, timeout=20)
response.raise_for_status()

# 3. Extract clean text and remove scripts/menus/footers
soup = BeautifulSoup(response.text, "html.parser")
for tag in soup(["script", "style", "noscript", "nav", "footer", "header"]):
    tag.decompose()

raw_text = soup.get_text(separator="\n")

# Clean up extra blank lines and spaces
lines = [re.sub(r"\s+", " ", line).strip() for line in raw_text.splitlines()]
clean_text = "\n".join(line for line in lines if line)

# 4. Save to a .txt file
with open(output_file, "w", encoding="utf-8") as f:
    f.write(f"App ID: {app_id}\n")
    f.write(f"Source URL: {policy_url}\n")
    f.write("=" * 60 + "\n\n")
    f.write(clean_text)

print(f"Saved successfully to {output_file} ({len(clean_text)} characters)")

