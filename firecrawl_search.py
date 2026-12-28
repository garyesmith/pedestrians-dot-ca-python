""" 
FIRECRAWL_SEARCH.PY

Uses the Firecrawl API to search News for new articles related to pedestrians; 
when found, inserts a draft collision record.

"""

import os
from supabase import create_client, Client
from firecrawl import Firecrawl

# --- Configuration ---------------------------------------------
SEARCH_TERMS = "pedestrian OR pedestrians OR \"man struck\" OR \"woman struck\" OR \"hit and run\" OR \"hit-and-run\" OR \"hit by driver\" OR \"hit by truck\" OR \"road safety\" OR \"Vision Zero\"" 
SEARCH_LOCATION = "Ontario, Canada"
SEARCH_DOMAINS = ["cp24.com", "citynews.ca", "ctvnews.ca", "cbc.ca", "thestar.com", "chch.com", "ottawacitizen.com", "theglobeandmail.com", "canoe.com", "torontosun.com", "globalnews.ca", "globaltoronto.com", "omnitv.ca", "nationalpost.com", "yorkregion.com", "bramptonguardian.com", "sudbury.com", "windsorstar.com", "nugget.ca", "niagaranow.com","sootoday.com","barrietoday.com"]
# ---------------------------------------------------------------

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
                    "hit_and_run_reported": False,
                    "under_influence_reported": False
                },
                on_conflict="url", 
                ignore_duplicates=True
            ).execute()
    )

print("\nInitializing script...")

# attempt the search
print("\nExecuting Firecrawl search query...")
try:

    # make firecrawl API search call
    fireCrawlApp = Firecrawl(api_key=firecrawlApiKey)
    searchResults=fireCrawlApp.search(  
        SEARCH_TERMS,
        limit=30,
        location=SEARCH_LOCATION,
        sources=["news"],
        tbs="qdr:w", # past week only
        include_domains=SEARCH_DOMAINS
    )

    # parse through search results and insert them
    print(f"- Firecrawl query returned success status.")
    articles=0
    for article in searchResults.news:
        if len(article.title)>0 and len(article.url)>0:
            if insertRecord(article.title, article.url):
                print(f"- Insertion of article '{article.title}' succeeded.")
                articles+=1
            else:
                print(f"- Insertion of article '{article.title}' failed.")

# handle any exceptions during Firecrawl search
except Exception as e:
    print(f"Firecrawl search failed with error: {e}")

print(f"\nInserted {str(articles)} records into supabase collisions table.")

print("\nScript complete.")