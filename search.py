import requests
import os
import json
from supabase import create_client, Client

# for local dev only, fails silently in production
from dotenv import load_dotenv
load_dotenv()

fireBaseUrl = "https://api.firecrawl.dev/v2/search"

supabaseUrl: str = os.environ.get("SUPABASE_URL")
supabaseKey: str = os.environ.get("SUPABASE_KEY")
firecrawlApiKey: str = os.environ.get("FIRECRAWL_API_KEY")

# do firebase search
def searchFirebase():
    payload = {
        "query": "\"pedestrian\" or \"man struck\" or \"woman struck\" or \"hit and run\"",
        "sources": [
            "news"
        ],
        "includeDomains": ["cp24.com", "citynews.ca", "ctvnews.ca", "cbc.ca", "thestar.com", "chch.com", "ottawacitizen.com", "theglobeandmail.com", "canoe.com", "torontosun.com", "globalnews.ca", "globaltoronto.com", "omnitv.ca", "nationalpost.com", "yorkregion.com", "bramptonguardian.com", "sudbury.com"],
        "categories": [],
        "tbs": "qdr:d",
        "limit": 20,
        "country": "CA",
        "location": "Ontario, Canada",
        "scrapeOptions": {
            "onlyMainContent": True,
            "maxAge": 172800000,
            "parsers": [],
            "formats": []
        }
    }
    headers = {
        "Authorization": "Bearer " + firecrawlApiKey,
        "Content-Type": "application/json"
    }
    response = requests.post(fireBaseUrl, json=payload, headers=headers)
    return response.json()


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
                    "cyclists_injured": 0,
                    "cyclists_fatal": 0,
                    "occupants_injured": 0,
                    "occupants_fatal": 0,
                    "hit_and_run": False,
                    "under_influence": False
                },
                on_conflict="url", 
                ignore_duplicates=True
            ).execute()
    )

print("\nInitializing script...")

print("\nSearching for articles...")
searchResults=searchFirebase()

searchData=searchResults['data']['news']

print(f"\nFound {len(searchData)} articles:")
for article in searchData:
    if insertRecord(article['title'], article['url']):
        print(f"- Insertion of article '{article['title']}' succeeded.")
    else:
        print(f"- Insertion of article '{article['title']}' failed.")

print("\nScript complete.")