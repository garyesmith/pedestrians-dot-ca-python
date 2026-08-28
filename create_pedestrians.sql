create table pedestrians (
  id uuid primary key default gen_random_uuid(),

  collision_id uuid not null
    references collisions(id)
    on delete cascade,

  age_exact integer,
  age_approximate text,
  gender text,

  outcome text not null
    check (outcome in ('injured', 'fatal', 'unknown')),

  created_at timestamptz not null default now(),
  updated_at timestamptz  not null default now()
);