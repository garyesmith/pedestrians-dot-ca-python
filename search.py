import requests
import os
from supabase import create_client, Client
from firecrawl import Firecrawl

# for local dev only, fails silently in production
from dotenv import load_dotenv
load_dotenv()

# get keys from env
supabaseUrl: str = os.environ.get("SUPABASE_URL")
supabaseKey: str = os.environ.get("SUPABASE_KEY")
firecrawlApiKey: str = os.environ.get("FIRECRAWL_API_KEY")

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

# do the search
print("\nSearching for articles...")
fireCrawlApp = Firecrawl(api_key=firecrawlApiKey)
searchResults=fireCrawlApp.search(  
    "pedestrian", 
    limit=20,
    location="Ontario, Canada",
    sources=["news"],
    tbs="qdr:d", # past day only
    include_domains=["cp24.com", "citynews.ca", "ctvnews.ca", "cbc.ca", "thestar.com", "chch.com", "ottawacitizen.com", "theglobeandmail.com", "canoe.com", "torontosun.com", "globalnews.ca", "globaltoronto.com", "omnitv.ca", "nationalpost.com", "yorkregion.com", "bramptonguardian.com", "sudbury.com", "windsorstar.com"]
)

# parse through search results and insert them
articles=0
for article in searchResults.news:
    if len(article.title)>0 and len(article.url)>0:
        if insertRecord(article.title, article.url):
            print(f"- Insertion of article '{article.title}' succeeded.")
            articles+=1
        else:
            print(f"- Insertion of article '{article.title}' failed.")

print(f"\nInserted {str(articles)} articles.")

print("\nScript complete.")