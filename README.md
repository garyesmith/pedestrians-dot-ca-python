# Pedestrian Collision Firecrawl search and Supabase insertion

Uses the Firecrawl API service to search for keywords related to pedestrian collisions in Ontario news articles, then inserts the results into a Supabase Postgres database table.

Scheduled via a GitHub action defined in `.github/workflows/actions.yaml`

Dependencies on env variables defined in GitHub repo under `settings` > `secrets & variables` > `actions` > `secrets`:
- FIRECRAWL_API_KEY
- SUPABASE_URL
- SUPABASE_KEY

Core search and insert functionality is located in `search.py`