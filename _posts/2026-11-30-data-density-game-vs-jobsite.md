---
published: true
date: 2026-11-30
title: "Data density: a video game match vs. a week on the jobsite"
description: "One competitive Counter-Strike match records about as many position samples as a week of worker tracking or half a day of dozer machine control. What to keep, and what to throw away."
kicker: "Opinion"
tags: [data, gnss, machine-control, data-engineering]
---

I wish I could tell you this post started with deep thoughts about IoT sensors and jobsite data streams. That would be a lie. It started as I was reminiscing about watching the Counter-Strike ELEAGUE Major in 2018, with the playoffs at the Agganis Arena in Boston. That's where I met one of the sharpest software engineers I know, a Ruby fan with strong opinions about code quality, and we've been best buds ever since. When most of the crowd is teenage gamers, the adults find each other fast: the dads, the recent college grads, and the folks ordering double Woodford Reserve bourbons at 11AM. As this blog will prove, the nerds will find eachother. Welcome!

Years later I pulled every match from that Major into a database, mostly for fun, right as I was planning a GPS machine-control demo. Thinking about both at once led to a comparison I can't stop thinking about: **one competitive match records about as many position samples as a week or two of tracking a worker on a jobsite, or a full shift of a dozer running machine control.**

## I've been watching data for 25 years

I've played Counter-Strike since the Half-Life mod days, and I still have the *Half-Life: Counter-Strike* CD-ROM with the disc in the case. 1.6 and CS:Source is where I really lived, usually as the entry fragger or the in-game leader: first through the door, or the one making the strategic calls and orchestrating where to go.

Here's the thing I didn't appreciate back then. There was no Twitch, and nobody was streaming video of a match. To watch the pros, you launched the game and joined the broadcast (known as HLTV), and your own copy of Counter-Strike rebuilt the match from a stream of data. Same with demos: you didn't download a video, you downloaded the match, and the game played it back. We were watching a data feed the whole time.

![The ELEAGUE Major stage in Boston: two giant screens showing a player's view over the FaZe Clan booth, arena lights glowing red](/assets/posts/data-density-game-vs-jobsite/boston-major-arena.jpg)
*The view from my seat at the Boston Major in 2018. Every frame on those screens was rebuilt from the same kind of data stream I'm about to pull apart.*

## The dataset

The matches are from a Counter-Strike Major played in Boston in 2018. Every match was recorded as a demo file, and a demo isn't a video. It's the server's whole simulation, tick by tick: every player's position, view angle, health, money and weapon, every grenade's arc, every shot and every kill. Each map is a couple hundred megabytes compressed, and two to four times that unpacked. That's a lot of data for an hour of competitive fun!

I wrote a small loader (Go, using the open-source `demoinfocs-golang` parser) that unpacks each demo and writes it into Postgres with PostGIS:

| Table | One row per |
|---|---|
| `matches`, `rounds`, `players` | map played, round, player per map (with the final scoreboard) |
| `kills`, `damages`, `weapon_fires` | kill, hit, shot, with positions and view angles |
| `grenades`, `flashes`, `bomb_events` | throw (with its full flight path), flashbang, plant or defuse |
| `player_frames` | **each player, sampled every 16 ticks**: position, view, health, money, weapon |

Positions land as PostGIS points, so the same spatial SQL I use for site data works on a video game map.

Two lessons came free with the build. First, the recordings drop a network packet now and again, sometimes losing the last kill of a round as the ticks count down to the round switch. The loader rebuilds those kills from the victim's health and the killer's scoreboard, flags them as `inferred`, and checks every player's totals against the in-game scoreboard. Second: (please sit down for this) real-world data is never complete, even when it comes from a computer.

## Where the bytes went

Here's the whole point of this post in one number: **97% of the database is `player_frames`.** The positions. Everything that actually *happened* in the Major (every kill, every bomb plant, every round won) fits in the last 3%, and the kills on their own are less than a tenth of a percent.

<div class="wide" markdown="0">
<figure class="viz" aria-labelledby="cs-storage-title">
  <div class="viz-top">
    <div>
      <h3 class="viz-title" id="cs-storage-title">Where 3.4 GB of Counter-Strike went</h3>
      <p class="viz-sub">Every table for all 50 maps of the 2018 Boston Major, measured as size on disk in Postgres (indexes included)</p>
    </div>
  </div>
  <div class="map-box" id="cs-storage-box">
    <svg id="cs-storage" role="img" aria-label="Bar chart: positions take 3.29 GB; every other table is 32 MB or less, and kills are 2.8 MB"></svg>
    <div class="tip" id="cs-storage-tip" hidden></div>
  </div>
</figure>
</div>

The numbers, straight from Postgres:

| | Rows | Size |
|---|---|---|
| Position samples (`player_frames`) | 12,320,930 | 3,370 MB |
| Kills | 8,501 | 2.8 MB |
| Whole database | | 3,466 MB |

That's roughly **1,450 breadcrumbs for every kill**. And remember, I already threw away 15 of every 16 ticks when I loaded it. At the full 128 a second, the positions alone would be around 54 GB.

The query, if you want to run it on your own database:

```sql
SELECT relname AS table_name,
       pg_size_pretty(pg_total_relation_size(relid)) AS size,
       n_live_tup AS approx_rows
FROM pg_stat_user_tables
ORDER BY pg_total_relation_size(relid) DESC;
```

## The comparison

A "tick" is one step of the server's simulation. In CS:GO, Valve's own matchmaking servers ran at 64 ticks a second, while pro LAN events and the competitive third-party services like FACEIT run at 128. A Major on LAN is the 128-tick case. With round numbers, for one player over a ~45-minute map:

| Source | Rate | Duration | Samples |
|---|---|---|---|
| One player, 64-tick server | 64 per second | ~45 minutes | 64 × 2,700 s ≈ **173,000** |
| One player, 128-tick LAN Major | 128 per second | ~45 minutes | 128 × 2,700 s ≈ **346,000** |
| A worker's GPS tag | 1 per second | 48 hours (a week of shifts) | 1 × 172,800 s ≈ **173,000** |
| A dozer on machine control | 10 per second | ~4.8 hours | 10 × 17,280 s ≈ **173,000** |

So a 64-tick match is about a week of worker tracking or half a day of machine control, and a 128-tick Major doubles that: two weeks of a worker, or a full shift of a dozer.

### A note on CS2 and "sub-tick"

This is a 2018 CS:GO data set, and the game has moved on. Valve and the CS2 team replaced the 64-vs-128 argument with what Valve calls **sub-tick**: the server still simulates at a fixed rate (64 a second on official CS2 servers), but every shot and movement input carries its exact timestamp *between* ticks. So the old "128 is better" debate is mostly history, and a CS2 demo would give you positions at 64 a second plus precisely timed actions.

That doesn't make the comparison moot. If anything, it makes the point of this post for me: CS2 samples the **tracks** at a fixed, modest rate and records the **events** with precise timestamps. That's exactly the split I'd want on a jobsite.

Same order of magnitude, wildly different value per sample. Every tick of the match matters to someone reviewing a fight. Most of the worker's week is someone standing roughly where they were a second ago.

Now scale the jobsite up. Thirty machines on machine control at 10 Hz, ten-hour days, a 200-day season:

> 30 machines × 10 samples/s × 36,000 s × 200 days ≈ **2.2 billion rows**

Add a hundred workers tagged at 1 Hz and that's another 720 million. My whole Major, at 8 samples a second, is 12.3 million position rows. One season of one big job is about 180 times that, and almost all of it is breadcrumbs.

## Tracks vs events, drawn

Here's one round, and not just any round. Round 41 of the Grand Final, overtime in the decider on Inferno: Cloud9 on CT, up 21–19, one round away from clinching their first Major. Every line is a player's track, sampled 8 times a second. The ✕s and the bomb are the events. Hover over anything.

One more thing: there's no map image underneath. That faint gray floor plan is every position sample from all 41 rounds of the map, drawn as dots. **The players' footsteps draw Inferno on their own.**

<div class="wide" markdown="0">
<figure class="viz" aria-labelledby="cs-round-title">
  <div class="viz-top">
    <div>
      <h3 class="viz-title" id="cs-round-title">The round that won the Major: tracks vs events</h3>
      <p class="viz-sub">Grand Final, map 3 on Inferno, round 41: Cloud9 on CT, FaZe Clan on T. The gray background is every position sample from the whole map.</p>
    </div>
  </div>
  <div class="decade-bar">
    <div class="unit-toggle" id="cs-rates" role="group" aria-label="Samples per second"></div>
  </div>
  <div class="stats">
    <div class="stat"><div class="k">Samples drawn</div><div class="v" id="cs-n">—</div><div class="s" id="cs-n-sub"></div></div>
    <div class="stat"><div class="k">Path length kept</div><div class="v" id="cs-len">—</div><div class="s">vs. 8 samples a second</div></div>
    <div class="stat"><div class="k">Events</div><div class="v">10</div><div class="s">8 kills, a plant and a defuse</div></div>
  </div>
  <div class="map-box" id="cs-round-box">
    <svg id="cs-round" role="img" aria-label="Map of round 41 on Inferno: player tracks for both teams, kills marked with crosses, and the bomb planted and defused at B site"></svg>
    <div class="tip" id="cs-round-tip" hidden></div>
  </div>
  <div class="legend">
    <span class="nd"><i class="sw" style="background:#2f6fd0"></i>Cloud9</span>
    <span class="nd"><i class="sw" style="background:#d1453b"></i>FaZe Clan</span>
    <span class="nd">✕ kill, colored by the killer's team</span>
    <span class="nd">◆ bomb planted · ○ bomb defused</span>
  </div>
  <details class="kill-feed">
    <summary>The kill feed, as a table</summary>
    <table>
      <thead><tr><th>Time after freeze</th><th>Killer</th><th>Victim</th><th>Weapon</th></tr></thead>
      <tbody>
        <tr><td>1:26</td><td>tarik (C9)</td><td>karrigan (FaZe)</td><td>M4A4</td></tr>
        <tr><td>1:31</td><td>NiKo (FaZe)</td><td>Stewie2K (C9)</td><td>AK-47</td></tr>
        <tr><td>1:32</td><td>autimatic (C9)</td><td>NiKo (FaZe)</td><td>M4A4</td></tr>
        <tr><td>1:38</td><td>tarik (C9)</td><td>olofmeister (FaZe)</td><td>M4A4</td></tr>
        <tr><td>1:39</td><td>rain (FaZe)</td><td>tarik (C9)</td><td>AK-47</td></tr>
        <tr><td>1:40</td><td>autimatic (C9)</td><td>rain (FaZe)</td><td>M4A4</td></tr>
        <tr><td>1:40</td><td>GuardiaN (FaZe)</td><td>plants the bomb at B</td><td></td></tr>
        <tr><td>1:41</td><td>GuardiaN (FaZe)</td><td>autimatic (C9)</td><td>AWP</td></tr>
        <tr><td>2:01</td><td>Skadoodle (C9)</td><td>GuardiaN (FaZe)</td><td>AWP</td></tr>
        <tr><td>2:09</td><td>RUSH (C9)</td><td>defuses the bomb</td><td></td></tr>
      </tbody>
    </table>
  </details>
</figure>
</div>
<script src="/assets/posts/data-density-game-vs-jobsite/density-data.js"></script>
<script src="/assets/posts/data-density-game-vs-jobsite/density.js"></script>

FaZe hit B and trade down to one: GuardiaN, alone against three, gets the bomb down and takes autimatic with the AWP. Twenty seconds later Skadoodle finds him from Ruins with an AWP of his own, RUSH defuses, and Cloud9 are Major champions. That's 8,397 position samples for one round, and the story fits in ten events.

The tracks come straight out of PostGIS:

```sql
SELECT name, ST_MakeLine(geom ORDER BY tick) AS path
FROM player_frames
WHERE match_id = 50 AND round_num = 41 AND is_alive
GROUP BY name;
```

## How much can you throw away?

Sampling every 16 ticks was already my first decision about what to throw away. The next question is how far you can push it before the picture changes. Use the buttons on the map above to see it, or read the numbers here. Path length is a good test: thin a track too much and it cuts corners, so it comes out shorter.

| Samples per second | Rows (round 41) | Size in Postgres | Total path, all players | vs. 8 / s |
|---|---|---|---|---|
| 8 (as loaded) | 8,397 | 2.3 MB | 2,506 m | 100% |
| 2 | 2,101 | 0.57 MB | 2,355 m | 94% |
| 1 | 1,053 | 0.29 MB | 2,215 m | 88% |
| 1 every 5 s | 215 | 0.06 MB | 1,692 m | 67% |

(Size uses the database's average of about 287 bytes per position row. Distances treat one game unit as an inch, which is the usual rule of thumb.)

```sql
-- keep every Nth sample of each player's track (8 per second -> 1 per second)
WITH numbered AS (
  SELECT name, tick, geom,
         row_number() OVER (PARTITION BY name ORDER BY tick) AS n
  FROM player_frames
  WHERE match_id = 50 AND round_num = 41 AND is_alive
)
SELECT name, count(*) AS samples,
       ST_Length(ST_MakeLine(geom ORDER BY tick)) AS path_len
FROM numbered
WHERE (n - 1) % 8 = 0
GROUP BY name;
```

I guessed one sample a second would keep nearly all of the path. It loses 12%, because pro players are twitchy: peeks, jiggles and strafes all happen in under a second. Drop to one sample every five seconds and a third of the movement disappears.

On a jobsite, a dozer moves at walking pace, so far less would do for anything except blade control. That's exactly the point: the right rate depends on the question. This is where data engineering is more art than science, and right where I love to hang out. You have to understand the data twice: once as it happens in the real world, and again as you rebuild it in the software and the schema. Getting both right is how you decide what to keep.

## Play with it yourself

The whole Grand Final decider is in a 5 MB SQLite file: rounds, players, kills, bomb events, clutches, and every player's position at one sample a second (about 56,000 rows). [Datasette Lite](https://lite.datasette.io/) runs it in your browser, nothing to install:

<p markdown="0"><a class="cta" href="https://lite.datasette.io/?install=datasette-charts&amp;url=https://fiftyshadesofgrading.com/assets/posts/data-density-game-vs-jobsite/cs-grand-final.db" target="_blank" rel="noopener">Open the Grand Final in Datasette Lite →</a></p>

Some questions to start with: who got the most kills with the AWP, which rounds went to a clutch, and how far each player ran in round 41?

## Sample at the rate the decision needs

The right sampling rate isn't "as fast as the hardware allows". It's as fast as the decision you're making needs:

- **Blade control** needs fast, precise positions (several per second, with RTK corrections), because the machine is cutting to grade in real time and the GPS is tied to a high frequency clock.
- **Worker safety** (is someone in the swing radius?) needs positions every second or so, and needs them *now*, not tomorrow. A contractor I worked for piloted worker tracking on its jobsites back around 2016. It was a powerful proof of concept, but if it changes how people behave on site, does it need to be more than that? Keeping folks safe was the name of the game. We even stretched every morning in the VDC office, right along with our colleagues and friends out on the site!
- **Productivity and progress** (how much did we move today?) are fine with a position every few seconds, or a summary at the end of the shift.
- **Fleet tracking** (where the heck is the excavator?) is fine at once a minute.

Store everything at the fastest rate and you pay for it in storage, bandwidth and slower queries, forever, for decisions nobody's making.

## Keep events forever, downsample tracks

Separate the **events** from the **tracks**:

- **Events** are the moments that mean something: cut-to-grade reached on a pad, a geofence entered, a machine idle for more than ten minutes, a lift completed. They're small, rare and valuable. Keep them forever.
- **Tracks** are the raw breadcrumbs. Keep them at full rate for a short while (days, not months) for troubleshooting and replay, then thin them out: one point a second, then one every ten, then just the daily footprint.

Pro match analysis already works this way. Nobody rewatches every tick of every round; they jump to the kills, the plants and the rotations, and those are events. My first real question for the match database was about one player's clutch rounds (more on that in a later post), and it never touched a single position sample. It ran entirely on kills and rounds.

## What this means for jobsite data

Construction is about to have the data volume problems that games and sports already solved. Every machine, tag and drone flight is a sensor now. Some lessons to borrow before the database fills up:

1. **Decide what questions you're answering** before choosing a sampling rate.
2. **Write events at the edge.** Let the machine or gateway decide "cut-to-grade reached" and send that, not just the stream of points that implies it.
3. **Put a retention policy on raw data** on day one, while it's still easy to agree on.
4. **Keep the derived stuff in the database,** where it can be queried, joined to the design surface and mapped.

A match file is a nice, contained way to practice all of this. The jobsite version is the same problem with mud on it.

---

*Counter-Strike, CS:GO, CS2, Half-Life and Steam are trademarks of Valve Corporation. This is a fan project and isn't affiliated with or endorsed by Valve. The match data comes from the event's public demo files, and the map is drawn from player positions, not Valve's artwork.*
