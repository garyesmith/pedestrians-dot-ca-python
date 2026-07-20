
# Utility script to update the city column for approved records that don't have one

# This was run before the functionality to automatically populate this field was
# added to the moderation tool.

import os
from supabase import create_client, Client

# for local dev only, fails silently in production
from dotenv import load_dotenv
load_dotenv()

# get keys from env
supabaseUrl: str = os.environ.get("SUPABASE_URL")
supabaseKey: str = os.environ.get("SUPABASE_KEY")

# function to retrieve all collision records with empty 'city' column
def getCollisionsWithNoCities():
    supabase: Client = create_client(supabaseUrl, supabaseKey)
    return (
        supabase.table("collisions")
        .select("*")
        .eq("category","collision")
        .eq("status","approved")
        .is_("city", "null")
        .execute()
    )

# function to update collision record with city name for matching ID
def updateCollisionCity(record_id, city):
    supabase: Client = create_client(supabaseUrl, supabaseKey)
    return (
        supabase.table("collisions")
        .update({"city": city})
        .eq("id", record_id)
        .execute()
    )

print("\nInitializing script...")

# retrieve all collision records with empty city column
collisions=getCollisionsWithNoCities()

print("There are " + str(len(collisions.data)) + " records to update.");

# loop through all records, extract the city from the 'location' address string,
# and then update the record's city value
for collision in collisions.data:
    id=collision.get("id")
    location=collision.get("location")
    if location and len(location):
        location = location.replace(", ON","").replace(", Canada","")
        parts = location.split(",")
        if parts:
            city=parts[-1].strip()
            print("Updating record with ID " + id + " to city " + str(city))
            updateCollisionCity(id, city)

print("\nScript complete.")