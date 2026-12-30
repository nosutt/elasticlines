-- Every city and disaster gets its own board, and names can be up to 12 letters, numbers or spaces. Existing scores are kept.
alter table public.evacuate_runs drop constraint if exists evacuate_runs_map_check;
alter table public.evacuate_scores drop constraint if exists evacuate_scores_map_check;
alter table public.evacuate_scores drop constraint if exists evacuate_scores_initials_check;
alter table public.evacuate_runs add constraint evacuate_runs_map_check check (map ~ '^(island|crescent|twins|nyc)(-(waves|fire|virus|kraken|meteors|nuke|ufos))?$');
alter table public.evacuate_scores add constraint evacuate_scores_map_check check (map ~ '^(island|crescent|twins|nyc)(-(waves|fire|virus|kraken|meteors|nuke|ufos))?$');
alter table public.evacuate_scores add constraint evacuate_scores_initials_check check (initials ~ '^[A-Z0-9]([A-Z0-9 ]{0,10}[A-Z0-9])?$');

create or replace function public.evacuate_start(p_map text) returns uuid language plpgsql security definer set search_path = '' as $$
declare v uuid;
begin
  if p_map is null or p_map !~ '^(island|crescent|twins|nyc)(-(waves|fire|virus|kraken|meteors|nuke|ufos))?$' then raise exception 'unknown map'; end if;
  delete from public.evacuate_runs where started < now() - interval '1 day';
  if (select count(*) from public.evacuate_runs where started > now() - interval '1 minute') > 300 then raise exception 'too busy'; end if;
  insert into public.evacuate_runs (map) values (p_map) returning id into v; return v;
end $$;

create or replace function public.evacuate_submit(p_run uuid, p_initials text, p_safe int) returns json language plpgsql security definer set search_path = '' as $$
declare r public.evacuate_runs; v_total int; v_min interval; v_name text := btrim(regexp_replace(upper(coalesce(p_initials, '')), '\s+', ' ', 'g')); v_flat text; v_id bigint; v_rank int; v_day date := (now() at time zone 'America/New_York')::date;
begin
  select * into r from public.evacuate_runs where id = p_run for update;
  if not found or r.used then raise exception 'this game was already scored'; end if;
  if r.map like 'nyc%' then v_total := 3432; v_min := interval '60 seconds'; else v_total := 920; v_min := interval '30 seconds'; end if;
  if p_safe is null or p_safe < 0 or p_safe > v_total then raise exception 'impossible score'; end if;
  if now() - r.started < v_min or now() - r.started > interval '6 hours' then raise exception 'impossible time'; end if;
  if v_name !~ '^[A-Z0-9]([A-Z0-9 ]{0,10}[A-Z0-9])?$' then raise exception 'use up to 12 letters or numbers'; end if;
  v_flat := replace(translate(v_name, '013457', 'OIEAST'), ' ', '');
  if v_flat in ('ASS','FUK','FUC','FUX','FCK','FKU','CUM','TIT','TITS','KKK','NIG','NGR','FAG','GAY','JEW','SEX','DIK','DIC','DICK','COC','COK','COCK','CNT','KNT','VAG','JIZ','PIS','SHT','WTF','NAZ','NAZI','HOE','HOR','SUC','SUK','RAP','RPE','RAPE','RAPIST','DIE','KYS','KIKE','SPIC','ANUS')
     or v_flat ~ '(FUCK|FUCC|SHIT|CUNT|NIGG|FAGG|BITCH|HITLER|PUSSY|WHORE|SLUT|PENIS|VAGINA|DICKHEAD|ASSHOLE|KILLYOUR)' then raise exception 'pick a different name'; end if;
  update public.evacuate_runs set used = true where id = p_run;
  insert into public.evacuate_scores (map, initials, safe, total, day) values (r.map, v_name, p_safe, v_total, v_day) returning id into v_id;
  select count(*) into v_rank from public.evacuate_scores s where s.map = r.map and s.day = v_day and (s.safe > p_safe or s.safe = p_safe and s.id <= v_id);
  return json_build_object('rank', v_rank, 'top', public.evacuate_top(r.map));
end $$;
revoke execute on function public.evacuate_start(text), public.evacuate_submit(uuid, text, int) from public;
grant execute on function public.evacuate_start(text), public.evacuate_submit(uuid, text, int) to anon, authenticated;
