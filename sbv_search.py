
""" 
SBV_SEARCH.PY

Scans a struckbyvehicle.ca JSON data endpoint for new source articles; when found, inserts a draft collision record.

Note: Struckbyvehicles.ca is an Ottawa-specific collision tracker operated by David Barrera. 
      The GitHub repository for the project is at https://github.com/davidbb/struckbyvehicle
      David has given permission for collision data in that application to be synced with this one. 

"""

import os
import json
import ijson
from urllib.request import urlopen
from supabase import create_client, Client

# for local dev only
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

print("\nInitializing StruckByVehicle.ca Ottawa script...\n")

url = "https://struckbyvehicle.ca/data/ottawa.json"

inserted = 0

with urlopen(url) as response:
    data = list(ijson.items(response, "item"))

    # Loop through only the newest 6 objects
    for item in reversed(data[-6:]):
        sources = item.get("sources", [])

        if sources:
            articleUrl = sources[0].get("url")

            if articleUrl:
                insertRecord(
                    "StruckByVehicle.ca Article",
                    articleUrl
                )

                print("Processed record with URL: " + articleUrl)
                inserted += 1
            else:
                print("Source URL is missing")
        else:
            print("No source URL found")

print(f"\n\nProcessed {inserted} articles.")
