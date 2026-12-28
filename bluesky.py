""" 
BLUESKY.PY

Retrieve oldest approved collision table record that has not yet been posted on Bluesky, builds 
a link preview card, and attempts to use the AT Protocol (atproto) to submit a post to the 
pedestrians.ca Bluesky account

"""

import os
import re
import urllib.request
from supabase import create_client, Client
from atproto import Client, models
from atproto.exceptions import AtProtocolError, UnauthorizedError
from linkpreview import link_preview
from datetime import datetime
from PIL import Image
from io import BytesIO

# for local dev only, fails silently in production
from dotenv import load_dotenv
load_dotenv()

# get keys from env
supabaseUrl: str = os.environ.get("SUPABASE_URL")
supabaseKey: str = os.environ.get("SUPABASE_KEY")
blueskyPwd: str = os.environ.get("BLUESKY_APP_PWD")

# function to retrieve oldest approved record that has not yet been posted on bluesky
def getNextUnpostedRecord():
    supabase: Client = create_client(supabaseUrl, supabaseKey)
    return (
        supabase.table("collisions")
        .select("*")
        .eq("status","approved")
        .eq("posted_on_bluesky", False)
        .order("collision_date", desc=False)
        .limit(1)
        .execute()
    )

# function to update bluesky posting status for record
def markRecordPosted(record_id, post_uri):
    supabase: Client = create_client(supabaseUrl, supabaseKey)
    return (
        supabase.table("collisions")
        .update({"posted_on_bluesky": True, "bluesky_post_uri": post_uri})
        .eq("id", record_id)
        .execute()
    )

def shrinkImage(image_bytes):
    print("Image is too large. Compressing...")

    image = Image.open(BytesIO(image_bytes))

    # Convert to RGB for JPEG
    if image.mode in ("RGBA", "P"):
        image = image.convert("RGB")

    # Resize if necessary
    max_width = 1200
    if image.width > max_width:
        ratio = max_width / image.width
        new_height = int(image.height * ratio)
        image = image.resize((max_width, new_height), Image.LANCZOS)

    # Compress until comfortably below the limit
    quality = 85

    while True:
        output = BytesIO()
        image.save(
            output,
            format="JPEG",
            quality=quality,
            optimize=True
        )

        if output.tell() <= 900_000:
            image_bytes = output.getvalue()
            break

        quality -= 5

        if quality < 30:
            raise ValueError("Could not compress image below 900 KB")

    print(f"Compressed image size: {len(image_bytes)} bytes")

    return image_bytes

# builds the link preview card, including image, to pass into the bluesky post
def buildLinkPreviewCard(client, post_url, post_title):

    try:
        preview = link_preview(post_url)
    except Exception as e:
        print(f"Could not obtain link_preview for URL {post_url}")
        print(f"Reason: {str(e)}")
        return None

    # Debug: Check if the library successfully parsed an image URL from the website
    print(f"Found image URL: {preview.image}")

    thumb_blob = None
    if preview.image:
        try:
            
            req = urllib.request.Request(preview.image, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=5) as response:

                content_type = response.headers.get("Content-Type", "").lower()
                image_bytes = response.read()

                # make sure the content type is actually a bitmap image
                print(f"Image content type is: {content_type}")
                if not content_type.startswith("image/") or content_type.startswith("image/svg"):
                    print(f"Preview URL is not a bitmap image, it is type {content_type}.")
                    print(f"Aborting preview card creation.")
                else:
                    print(f"Successfully downloaded image data. Size: {len(image_bytes)} bytes")

                    # If the image size is too large, shrink it to stay under bluesky limit
                    if len(image_bytes) > 900_000:
                        image_bytes = shrinkImage(image_bytes)

                    # Attempt to upload to Bluesky
                    upload_resp = client.upload_blob(image_bytes)
                    thumb_blob = upload_resp.blob
                    print("Successfully uploaded image blob to Bluesky.")
                
        except Exception as e:
            print(f"Failed to process card thumbnail for URL: {preview.image}")
            print(f"Error details: {str(e)}")
    else:
        print("No image URL was found on the website by the link_preview library.")

    # structure the link card using the extracted preview object attributes
    link_card = models.AppBskyEmbedExternal.Main(
        external=models.AppBskyEmbedExternal.External(
            uri=post_url,
            title=preview.title or post_title,
            description=preview.description or "",
            thumb=thumb_blob
        )
    )

    return link_card or None

# get the olded collision record due to be posted
nextPost=getNextUnpostedRecord()

print("Retrieved " + str(len(nextPost.data)) + " record to post on Bluesky.");

post=[] # list to build out the parts of bluesky post text, later merged into a string

if len(nextPost.data)==1:

    # split out individual record values
    id=nextPost.data[0].get("id")
    title=nextPost.data[0].get("title")
    url=nextPost.data[0].get("url")
    category=nextPost.data[0].get("category")
    peds_injured=nextPost.data[0].get("pedestrians_injured")
    peds_fatal=nextPost.data[0].get("pedestrians_fatal")

    print(f"Title of the article is '{title}'")

    # for collisions, get the location value and do some formatting and cleanup
    if category=="collision":
        location=re.sub(r", on, canada", "", nextPost.data[0].get("location"), flags=re.IGNORECASE)
        location=location.replace(" at ", " and ")

    # get the date and do some date formatting
    collision_date_raw = nextPost.data[0].get("collision_date")
    collision_date_obj = datetime.strptime(collision_date_raw, "%Y-%m-%d")
    collision_date_pretty = f"{collision_date_obj:%B} {collision_date_obj.day}, {collision_date_obj:%Y}" # cross platform win/linux formatting without lead 0 on day

    # build content of the bluesky post depending on record type
    if category=="news":
        post=f""
    elif category=="collision":
        post.append("COLLISION: ")
        if (peds_fatal==1):
            post.append("1 pedestrian fatality")
        elif (peds_fatal>1):
            post.append(f"{str(peds_fatal)} pedestrian fatalities")
        if (peds_fatal>0 and peds_injured>0):
            post.append(" and ")
        if (peds_injured==1):
            post.append("1 pedestrian injured")
        elif (peds_injured>1):
            post.append(f"{str(peds_injured)} pedestrians injured")
        if (peds_fatal==0 and peds_injured==0):
            post.append("Occurred")
        post.append(f" at {location} on {collision_date_pretty}")
        post.append(f".")

    post_text="".join(post)

    client = Client() # init blueskey client

    # attempt to login to bluesky
    try: 
        client.login('pedestrians.ca', os.environ.get("BLUESKY_APP_PWD"))
    except UnauthorizedError as e: # catch authentication errors
        print(f"Bluesky authentication failed: Check your credentials. Details: {e}")

    # build the preview card object, including thumbnail image if available
    post_card=buildLinkPreviewCard(client, url, title)

    if (post_card is None):
        print(f"No preview card available, skipping post.")
        markRecordPosted(id, "skipped")
    else:
        try:
            post = client.send_post(text=post_text, embed=post_card)
            print(f"Bluesky posting SUCCESSFUL: {post.uri}")
            markRecordPosted(id, post.uri)

        except AtProtocolError as e: # catch other general bluesky errors
            print(f"Bluesky posting FAILED: {e}")

        except Exception as e: # catch anything else
            print(f"Bluesky posting FAILED: {e}")

else:
    print(f"No new collision records available for posting.")

print("Script completed.")