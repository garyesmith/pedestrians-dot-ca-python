""" 
FIRECRAWL_SEARCH.PY

Searches a fixed list of XML/RSS news feeds (defined below) and extracts any pedestrian-related
url matches, reformats them, and inserts them into the supbase 'collisions' table for moderation

"""

import requests
import xml.etree.ElementTree as ET
import re
from urllib.parse import urlparse, unquote
import os
from supabase import create_client, Client

# --- Configuration ---------------------------------------------
SITEMAP_URLS = [
    "https://rss.cbc.ca/lineup/topstories.xml",
    "https://rss.cbc.ca/lineup/canada.xml",
    "https://globalnews.ca/news-sitemap.xml",
    "https://torontosun.com/sitemap.xml",
    "https://nationalpost.com/sitemap.xml",
    "https://ottawacitizen.com/sitemap.xml",
    "https://www.thestar.com/tncms/sitemap/news.xml",
    "https://www.yorkregion.com/tncms/sitemap/news.xml",
    "https://www.bramptonguardian.com/tncms/sitemap/news.xml",
    "https://windsorstar.com/sitemap.xml",
    "https://www.mississauga.com/tncms/sitemap/news.xml",
    "https://www.thespec.com/tncms/sitemap/news.xml",
    "https://lfpress.com/sitemap.xml"
]
KEYWORDS = [
    "pedestrian",
    "hit-and-run",
    "hit-run",
    "man-struck", # will also match "woman-struck"
    "man-injured", # will also match "woman-injured"
    "person-struck",
    "person-injured",
    "struck-and-killed",
    "struck-killed",
    "struck-by-",
    "-hit-by",
    "road-safety",
    "vision_zero"
]
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept": "application/xml, text/xml, application/rss+xml, */*",
    "Accept-Encoding": "gzip, deflate, br",
}
# ---------------------------------------------------------------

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

def fetch_xml(url):
    """Download XML content into memory."""
    response = requests.get(
        url,
        headers=HEADERS,
        timeout=(5, 15)
    )
    response.raise_for_status()
    return response.content


def parse_xml(xml_content):
    """Parse XML and return root element."""
    return ET.fromstring(xml_content)


def extract_locs(root):
    """
    Extract URLs from:
    - standard sitemap <url><loc>
    - RSS <link>
    """
    urls = []

    for elem in root.iter():

        # Strip XML namespace
        tag = elem.tag.split("}")[-1]

        if tag == "loc" and elem.text:
            urls.append(elem.text.strip())

        elif tag == "link" and elem.text:
            urls.append(elem.text.strip())

    return urls

def clean_title(title):
    replacements = {
        "Cbc": "CBC",
        "Rcmp": "RCMP",
        "Us": "US",
        "Nfl": "NFL",
    }

    for old, new in replacements.items():
        title = title.replace(old, new)

    return title.title()

def is_sitemap_index(root):
    """Detect sitemap indexes."""
    return any(
        elem.tag.endswith("sitemap")
        for elem in root.iter()
    )


def extract_title_from_url(url):
    """
    Extract article slug from news URLs.

    Handles:
    /news/ottawa/pedestrian-hit.html
    /news/world/article-title/article_1234abcd.html
    """

    parsed = urlparse(url)

    path = unquote(parsed.path).rstrip("/")

    parts = path.split("/")

    if not parts:
        return None

    slug = parts[-1]

    # Remove extension
    slug = re.sub(r"\.(html?|php)$", "", slug, flags=re.I)

    # TownNews/BLOX style:
    # article_<uuid>
    if re.match(
        r"^article_[0-9a-f-]+$",
        slug,
        flags=re.I
    ):
        if len(parts) >= 2:
            slug = parts[-2]

    return clean_title(slug.replace("-", " "))


def matches_keywords(url):
    lower = url.lower()

    return any(
        keyword in lower
        for keyword in KEYWORDS
    )


def process_sitemap(url, visited=None):
    """
    Recursively process sitemap indexes.
    """

    if visited is None:
        visited = set()

    if url in visited:
        return []

    visited.add(url)

    matches = []

    try:
        xml = fetch_xml(url)
        root = parse_xml(xml)

    except Exception as e:
        print(f"\nSkipping {url}: {e}")
        return matches


    urls = extract_locs(root)


    # Sitemap index: recurse
    if is_sitemap_index(root):

        for child in urls:
            matches.extend(
                process_sitemap(child, visited)
            )

    else:

        for article_url in urls:

            if matches_keywords(article_url):

                title = extract_title_from_url(article_url)

                if title:
                    matches.append(
                        {
                            "title": title,
                            "url": article_url
                        }
                    )

    return matches


# -------------------------
# Main crawler
# -------------------------

print("\nInitializing script...\n")

results = []

for sitemap in SITEMAP_URLS:
    print(f"\nProcessing {sitemap}")

    results.extend(
        process_sitemap(sitemap)
    )


# Remove duplicates
unique_results = {
    item["url"]: item
    for item in results
}

results = list(unique_results.values())

print("\n")

# insert matching records into supabase
articles=0
for item in sorted(results, key=lambda x: x["title"]):
    if len(item["title"])>0 and len(item["url"])>0:
        if insertRecord(item["title"], item["url"]):
            print(f"- Insertion of article '{item["title"]}' succeeded.")
            articles+=1
        else:
            print(f"- Insertion of article '{item["title"]}' failed.")


print(f"\n\nInserted {str(articles)} articles.")