

print("Script disabled. Aborting.")
import sys
sys.exit()

import os
from supabase import create_client, Client
from tavily import TavilyClient

# for local dev only, fails silently in production
from dotenv import load_dotenv
load_dotenv()

# get keys from env
supabaseUrl: str = os.environ.get("SUPABASE_URL")
supabaseKey: str = os.environ.get("SUPABASE_KEY")
tavilyApiKey: str = os.environ.get("TAVILY_API_KEY")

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
                    "other_injured": 0,
                    "other_fatal": 0,
                    "occupants_injured": 0,
                    "occupants_fatal": 0,
                    "hit_and_run_reported": False,
                    "under_influence_reported": False
                },
                on_conflict="url", 
                ignore_duplicates=True
            ).execute()
    )

print("\nInitializing script...")

# attempt the search
print("\nExecuting Tavily search query...")
try:

    tavily_client = TavilyClient(api_key=tavilyApiKey)

    allowed_domains = [
        "cp24.com", "citynews.ca", "ctvnews.ca", "cbc.ca", 
        "thestar.com", "chch.com", "ottawacitizen.com", 
        "theglobeandmail.com", "canoe.com", "torontosun.com", 
        "globalnews.ca", "globaltoronto.com", "omnitv.ca", 
        "nationalpost.com", "yorkregion.com", "bramptonguardian.com", 
        "sudbury.com", "windsorstar.com", "nugget.ca", "niagaranow.com","sootoday.com","barrietoday.com"
    ]

    searchResults = tavily_client.search(
        query='"pedestrian" OR "man struck" OR "woman struck" OR "hit-and-run" OR "hit and run" OR "road safety" OR "Vision Zero"',
        exact_match=True,
        topic="news",                       # Targets the Tavily News Agent
        include_domains=allowed_domains,    # Restricts search to your specific list
        country="Canada",
        #start_date="2026-01-01",            # Filters results after specific dae
        #end_date="2026-03-31",              # Filters results before specific date
        time_range="week",                # Filters most recent week (comment out start_date and end_date)
        max_results=30,                     # Adjust based on how many results you need
        search_depth="advanced"                # Recommended for precise cross-referencing
    )

    # parse through search results and insert them
    print(f"- Tavily query returned success status.")
    articles=0
    for article in searchResults.get("results", []):
        url = article.get("url")
        title = article.get("title")
        if len(title)>0 and len(url)>0:
            if insertRecord(title, url):
                print(f"- Insertion of article '{title}' succeeded.")
                articles+=1
            else:
                print(f"- Insertion of article '{title}' failed.")        

# handle any exceptions during Firecrawl search
except Exception as e:
    print(f"Tavily search failed with error: {e}")

print(f"\nInserted {str(articles)} records into supabase collisions table.")

print("\nScript complete.")