/* CREATE TABLES

Run this script manually in Supabase to create the three main database tables in the 'public' schema.

- If required, modify these queries to create the same tables in the 'dev' schema.

- For creation of the associated 'census_districts' table see scripts under the /census folder in this repository.

*/

-- Collisions table stores data about each individual collision, as well as news articles, determined by the 'category' column
create table public.collisions (
  id uuid not null default gen_random_uuid (),
  created_at timestamp with time zone not null default now(),
  status text null default 'draft'::text,
  title text null,
  url text null,
  source text null,
  collision_date date null,
  collision_timeofday text null,
  latitude double precision null,
  longitude double precision null,
  pedestrians_injured smallint null default '0'::smallint,
  pedestrians_fatal smallint null default '0'::smallint,
  hit_and_run_reported boolean not null default false,
  under_influence_reported boolean not null default false,
  category text null,
  location text null,
  city text null,
  image_url text null,
  posted_on_bluesky boolean not null default false,
  bluesky_post_uri text null,
  vehicle_type text null,
  road_type text null,
  "census_CDUID" text null,
  "census_CDNAME" text null,
  "census_CDTYPE" text null,
  updated_at timestamp with time zone null,
  constraint collisions_pkey primary key (id),
  constraint collisions_url_key unique (url)
) TABLESPACE pg_default;

-- Pedestrians table stores data about each individual pedestrian injured or killed, associated to Collisions table by 'collision_id' column
create table public.pedestrians (
  id uuid not null default gen_random_uuid (),
  collision_id uuid not null,
  age text null default 'unknown'::text,
  gender text null default 'unknown'::text,
  outcome text not null default 'unknown'::text,
  created_at timestamp with time zone not null default now(),
  updated_at timestamp with time zone not null default now(),
  constraint pedestrians_pkey primary key (id),
  constraint pedestrians_collision_id_fkey foreign KEY (collision_id) references collisions (id) on delete CASCADE,
  constraint pedestrians_outcome_check check (
    (
      outcome = any (
        array['injured'::text, 'fatal'::text, 'unknown'::text]
      )
    )
  )
) TABLESPACE pg_default;

-- Sources table stores display name used in interface for each domain used in source URLs for Collisions and news
create table public.sources (
  id uuid not null default gen_random_uuid (),
  domain text not null,
  full_name text not null,
  constraint sources_pkey primary key (id),
  constraint sources_domain_key unique (domain)
) TABLESPACE pg_default;