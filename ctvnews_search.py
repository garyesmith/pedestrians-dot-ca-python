""" 
CTVNEWS_SEARCH.PY

Searches CTV News URLs for new articles related to pedestrians; 
when found, inserts a draft collision record.

"""

import requests
import os
import json
from supabase import create_client, Client

# for local dev only, fails silently in production
from dotenv import load_dotenv
load_dotenv()

# get keys from env
supabaseUrl: str = os.environ.get("SUPABASE_URL")
supabaseKey: str = os.environ.get("SUPABASE_KEY")

# insert single record into supabase
def insertRecord(articleTitle, articleUrl):
    supabase: Client = create_client(supabaseUrl, supabaseKey)
    return (
        supabase.table("collisions")
        .upsert({
                    "status": "draft",
                    "title": articleTitle,
                    "url": articleUrl,
                    "source": "",
                    "collision_date": None,
                    "collision_timeofday": None,
                    "latitude": None,
                    "longitude": None,
                    "pedestrians_injured": 0,
                    "pedestrians_fatal": 0,
                    "hit_and_run_reported": False,
                    "under_influence_reported": False
                },
                on_conflict="url", 
                ignore_duplicates=True
            ).execute()
    )

def fetch_json(url):
    response = requests.get(
        url,
        headers=HEADERS,
        timeout=(5, 15)
    )
    response.raise_for_status()
    return response.content

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "application/xml, text/xml, application/rss+xml, */*",
    "Accept-Encoding": "gzip, deflate, br",
}

print("\nInitializing script...\n")

# CTV queryly search url. batchsize is 10, pdate=-1 means within one day, but if there's not enough older records will be included
url='https://api.queryly.com/json.aspx?queryly_key=8eea35fe3eed49d5&query=pedestrian&endindex=0&batchsize=10&timezoneoffset=300&pdate=-1';

raw_json = fetch_json(url)

parsed_data = json.loads(raw_json)

articles=0
for item in parsed_data["items"]:
    print("- Inserting '"+item["title"] +"'")
    insertRecord(item["title"],'https://www.ctvnews.ca'+item['link']);
    articles+=1

print(f"\n\nInserted {str(articles)} articles.")