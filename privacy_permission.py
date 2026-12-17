# Fetch lines from privacy policy based on keywords from permission.
# Author: Tanvir Hossain Dihan

import re
from bs4 import BeautifulSoup
from google_play_scraper import app, permissions
import requests

app_id = 'com.imo.android.imoim'

# 1. Get the privacy policy URL from Google Play
details = app(app_id, lang='en', country='us')
policy_url = details.get('privacyPolicy')
print("Privacy Policy URL:", policy_url)

# 2. Fetch and clean the policy webpage text
resp = requests.get(policy_url, timeout=15, headers={'User-Agent': 'Mozilla/5.0'})
soup = BeautifulSoup(resp.text, 'html.parser')
for tag in soup(['script', 'style', 'nav', 'footer', 'header']):
    tag.decompose()
policy_text = ' '.join(soup.get_text(separator=' ').split())

# 3. Search each permission category and print matching sentences
keywords = {
    'Contacts & Identity': r'contacts?|address book|phone book',
    'Location': r'location|gps|geolocation|ip address',
    'Phone & Call Log': r'call log|call history|call records?',
    'Device ID': r'device id|imei|device information|unique identifier',
    'Camera': r'camera',
    'Microphone': r'microphone|audio|voice',
    'Storage / Media': r'storage|gallery|files|usb',
    'Wi-Fi Info': r'wi-?fi|network connection',
}

sentences = re.split(r'(?<=[.!?])\s+', policy_text)

for category, pattern in keywords.items():
    matches = [s for s in sentences if re.search(pattern, s, re.IGNORECASE)]
    print(f"\n=== {category} ({len(matches)} matches) ===")
    for m in matches[:3]:  # show first 3 matching sentences
        print(" -", m[:250])