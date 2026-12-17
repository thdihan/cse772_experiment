# Fetch permissions for any google app
# Author: Tanvir Hossain Dihan

import json
from google_play_scraper import permissions

app_id = 'com.imo.android.imoim'
output_file = f'{app_id}_permissions.json'

result = permissions(
    app_id,
    lang='en',     # defaults to 'en'
    country='us',  # defaults to 'us'
)

print(result)

with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(result, f, indent=4, ensure_ascii=False)

print(f'Saved permissions to {output_file}')