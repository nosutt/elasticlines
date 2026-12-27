-- Evacuate: high scores of the day. Players can only use the three functions; nobody can touch the tables directly.
create table if not exists public.evacuate_runs (id uuid primary key default gen_random_uuid(), map text not null check (map in ('island','nyc')), started timestamptz not null default now(), used boolean not null default false);
create table if not exists public.evacuate_scores (id bigint generated always as identity primary key, map text not null check (map in ('island','nyc')), initials text not null check (initials ~ '^[A-Z]{3}$'), safe int not null check (safe >= 0), total int not null check (total > 0), day date not null, at timestamptz not null default now());
create index if not exists evacuate_scores_day on public.evacuate_scores (map, day, safe desc, at);
alter table public.evacuate_runs enable row level security;
alter table public.evacuate_scores enable row level security;
revoke all on public.evacuate_runs, public.evacuate_scores from anon, authenticated;

-- today's ten best, by the New York date
create or replace function public.evacuate_top(p_map text) returns json language sql stable security definer set search_path = '' as $$
  select coalesce(json_agg(json_build_object('initials', t.initials, 'safe', t.safe, 'total', t.total) order by t.safe desc, t.at), '[]'::json)
  from (select * from public.evacuate_scores s where s.map = p_map and s.day = (now() at time zone 'America/New_York')::date order by s.safe desc, s.at limit 10) t $$;

-- a game begins
create or replace function public.evacuate_start(p_map text) returns uuid language plpgsql security definer set search_path = '' as $$
declare v uuid;
begin
  if p_map is null or p_map not in ('island','nyc') then raise exception 'unknown map'; end if;
  delete from public.evacuate_runs where started < now() - interval '1 day';
  if (select count(*) from public.evacuate_runs where started > now() - interval '1 minute') > 300 then raise exception 'too busy'; end if;
  insert into public.evacuate_runs (map) values (p_map) returning id into v; return v;
end $$;

-- a game ends: one score per game, not faster than the game can be played, not better than is possible
create or replace function public.evacuate_submit(p_run uuid, p_initials text, p_safe int) returns json language plpgsql security definer set search_path = '' as $$
declare r public.evacuate_runs; v_total int; v_max int; v_min interval; v_name text := upper(coalesce(p_initials, '')); v_id bigint; v_rank int; v_day date := (now() at time zone 'America/New_York')::date;
begin
  select * into r from public.evacuate_runs where id = p_run for update;
  if not found or r.used then raise exception 'this game was already scored'; end if;
  if r.map = 'island' then v_total := 920; v_max := 860; v_min := interval '50 seconds'; else v_total := 3432; v_max := 3390; v_min := interval '100 seconds'; end if;
  if p_safe is null or p_safe < 0 or p_safe > v_max then raise exception 'impossible score'; end if;
  if now() - r.started < v_min or now() - r.started > interval '6 hours' then raise exception 'impossible time'; end if;
  if v_name !~ '^[A-Z]{3}$' then raise exception 'three letters, please'; end if;
  if v_name in ('ASS','FUK','FUC','FUX','FCK','FKU','CUM','TIT','KKK','NIG','NGR','FAG','GAY','JEW','SEX','DIK','DIC','COC','COK','CNT','KNT','VAG','JIZ','PIS','SHT','WTF','NAZ','HOE','HOR','SUC','SUK','RAP','RPE','DIE','KYS') then raise exception 'pick other letters'; end if;
  update public.evacuate_runs set used = true where id = p_run;
  insert into public.evacuate_scores (map, initials, safe, total, day) values (r.map, v_name, p_safe, v_total, v_day) returning id into v_id;
  select count(*) into v_rank from public.evacuate_scores s where s.map = r.map and s.day = v_day and (s.safe > p_safe or s.safe = p_safe and s.id <= v_id);
  return json_build_object('rank', v_rank, 'top', public.evacuate_top(r.map));
end $$;
revoke execute on function public.evacuate_top(text), public.evacuate_start(text), public.evacuate_submit(uuid, text, int) from public;
grant execute on function public.evacuate_top(text), public.evacuate_start(text), public.evacuate_submit(uuid, text, int) to anon, authenticated;
