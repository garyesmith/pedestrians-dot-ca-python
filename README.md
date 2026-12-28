# Pedestrians.ca Python Scripts

This repository contains Python scripts for the [Pedestrians.ca](https://www.pedestrians.ca/) collision tracker website. 

Source code for that Next.js application can be found in the separate [pedestrians-dot-ca-nextjs](https://github.com/garyesmith/pedestrians-dot-ca-nextjs) GitHub repository.

These scripts primarily interact with the application through the Supabase Postgres database, and are executed either manually, or by scheduled GitHub Actions.

## Scheduled GitHub Action Scripts

The following script is scheduled for execution via a GitHub action defined in `.github/workflows/bluesky.yaml`

- `bluesky.py` - Retrieve oldest approved collision table record that has not yet been posted on Bluesky, builds a link preview card, and attempts to use the AT Protocol (atproto) to submit a post to the pedestrians.ca Bluesky account.

The following scripts are scheduled for execution via a GitHub action defined in `.github/workflows/searches.yaml`

- `cleanup.py` - Deletes all "hidden" (rejected) collision records older than 2 weeks.

- `ctvnews_search.py` - Searches CTV News URLs for new articles related to pedestrians; when found, inserts a draft collision record.

- `firecrawl_search.py` - Uses the Firecrawl API to search multiple news sources for new articles related to pedestrians; when found, inserts a draft collision record.

- `sbv_search.py` - Scans a struckbyvehicle.ca JSON data endpoint for new source articles; when found, inserts a draft collision record.

- `xml_search.py` - Searches a fixed list of XML/RSS news feeds for pedestrian related news articles; when found, inserts a draft collision record.



## Helper Scripts

`/census` - This folder contains various scripts that were used to reformat and populate Canadian Census data for use on the Analysis section of the Pedestrians.ca application.

## Environment Variable Dependencies

The above scripts may expect the following environment variables to be defined in GitHub repo under `settings` > `secrets & variables` > `actions` > `secrets`:
- FIRECRAWL_API_KEY
- SUPABASE_URL
- SUPABASE_KEY
- BLUESKY_APP_PWD