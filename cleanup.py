""" 
CLEANUP.PY

Deletes all "hidden" status records older than 2 weeks from the collision table

Note: we need to leave them there for a while so unwanted articles don't keep getting re-inserted
      by the other search scripts -- url is a unique indexed field

"""

import os
from supabase import create_client, Client
from datetime import datetime, timedelta, timezone

# for local dev only, fails silently in production
from dotenv import load_dotenv
load_dotenv()

# get keys from env
supabaseUrl: str = os.environ.get("SUPABASE_URL")
supabaseKey: str = os.environ.get("SUPABASE_KEY")

supabase: Client = create_client(supabaseUrl, supabaseKey)

def getTotalRows():
    response = (
        supabase.table("collisions")
        .select("*", count="exact", head=True)
        .execute()
    )
    return response.count

print("\nBeginning collisions table cleanup script.")
print("\nTotal collisions rows before cleanup: " + str(getTotalRows()))

cutoff = datetime.now(timezone.utc) - timedelta(weeks=2)

response = (
    supabase.table("collisions")
    .delete()
    .eq("status", "hidden")
    .lt("created_at", cutoff.isoformat())
    .execute()
)

print("\nTotal collisions rows remaining after cleanup: " + str(getTotalRows()))

# set clearly non-pedestrian-related content to hidden
terms = [
    "shooting",
    "stabbing",
    "stabbed",
    "assault",
    "altercation",
    "roster",
    "blue-jays",
    "leafs",
    "earthquake",
    "flight",
    "airline",
    "fire",
    "injured-list",
    "calgary",
    "edmonton",
    "vancouver",
    "c-train",
    "montreal",
    "halifax",
    "regina",
    "hit-by-pitch",
    "hit-by-injuries",
    "hit-by-tariffs",
    "hit-by-a pitch",
    "hit-by-gunfire",
    "struck-by-gunfire",
    "struck-by-bullet",
    "struck-by-injuries"
]

# build list of ilike comparison using a "PostgREST filter expressions" like ?or=(age.lt.18,age.gt.21)
# (see: https://docs.postgrest.org/en/v14/references/api/tables_views.html)
conditions = ",".join(
    f"url.ilike.%{term}%"
    for term in terms
)

try:
    response = (
        supabase
        .table("collisions")
        .update({"status": "hidden"})
        .or_(conditions)
        .execute()
    )
    print("Successfully hid unrelated topics.")

except Exception as e:
    print(f"Attempt to hide unrelated topics failed: {response.error}")

print("\nScript completed.")