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

print("\nScript completed.")