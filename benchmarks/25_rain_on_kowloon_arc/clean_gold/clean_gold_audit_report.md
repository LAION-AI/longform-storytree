# Gate-0 Deep Plausibility, Continuity & Clean-Gold Audit Report: `25_rain_on_kowloon_arc`

## 1. Executive Summary & Clean-Gold Seal

- **World ID:** `25_rain_on_kowloon_arc` (*Rain on Kowloon Arc: Salt on the Ledger*, 18+ Adult HBO Prestige Cyberpunk Neo-Noir & Harbor Conspiracy Thriller, 5-Season 320-Beat Companion RPG Rollout, Female PC `RINA`)
- **Format / Cohort:** `rpg` (`rpg_batch2`), `is_dual_ledger: false`
- **Scope Audited:** Full multi-pass Gate-0 deterministic scan + full-verbatim 5-season semantic, epistemic, physical, geographic, orbital/deep-space, prop-custody, and continuity audit across all **320 beats** (`beats.jsonl` -- inspecting BOTH `player_input` AND `clean_script` / `screenplay_beat.script` -- `FULL_SCREENPLAY.fountain`, `world_state.json`, and `seeds/25_rain_on_kowloon_arc.json`), covering Seasons 1-5 (`Beats 1-64`, `65-128`, `129-192`, `193-256`, `257-320`), all four season seams (`B64->65`, `B128->129`, `B192->193`, `B256->257`), and cross-season canon invariants.
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `4c6d6d185f8065e63434986a5073592fa9e2142ae5dbb15d47c4e937b51cb71e`
- **Clean-Gold Bundle Size (`clean_gold_story.txt`):** `320` units | **`200,367` total words** | **`~266,488` estimated tokens**
- **Visible Screenplay Size (`FULL_SCREENPLAY.fountain`):** **`144,348` visible words** (avg `451.1`, min `294`, max `602`) | **`~191,982` approx visible tokens** | `benchmark_qa.jsonl`: **`829` QA items**
- **Total Repairs Applied:** **`718` atomic surgical patches** across **`271` unique beats** (`beats.jsonl` and `world_state.json` repaired in-place + `FULL_SCREENPLAY.fountain` and `benchmark_qa.jsonl` regenerated cleanly via `RPGStateEngine.load_checkpoint` -> `export_human_screenplay` / `export_benchmark_qa`)
- **Final Tier-1 Deterministic Audit (`forensic_audit.py`):**
  - **Hard Issues:** **`0`**
  - **Warnings:** **`0`**
  - **Em-dashes / En-dashes:** **`0`** / **`0`** (also stripped `4` em-dashes from `world_state.json` `arc_summaries`)
  - **`\bPERMA\b` Leaks:** **`0`**
  - **Non-ASCII Characters:** **`0`** (normalized `2` stray `café` -> `cafe` in B167/B170 PI)
  - **Active Triggers:** **`[]`** (`14` expired triggers)
  - **Strict ISO Clock Monotonicity (`2074-11-12T23:44:00Z` -> `2075-02-13T09:30:00Z`):** **`320 / 320` strictly monotonic (`0` backward or duplicate timestamps)**
  - **Scene Header `HH:MM` vs ISO Clock Sync:** **`0` mismatches** (fixed `B252` non-standard `11:58 AM -> 12:00 PM` header and synced all adjusted beat headers)
  - **Exact 2074-2075 Gregorian Calendar Weekday Verification:** **`0` mismatches** (repaired systemic `+1` weekday drift across Beats `96-320`)
  - **Adult 22+ Content Firewall:** **`100%` verified spotless** (zero minor sexualization; eliminated accidental `"thirteen-year-old ghost"` misphrasing for 40+ Senior Rigger Ingrid Lindholm in B243 and polished `"kid"` enforcer wording in B106)

---

## 2. Deterministic & Tier-1 Mechanical Audit Summary

| Check | Pre-Repair | Post-Repair | Status |
| :--- | :---: | :---: | :---: |
| Beat count (`beats.jsonl` & `FULL_SCREENPLAY.fountain`) | `320` | `320` | PASS |
| Tier-1 Hard Mechanical Issues (`forensic_audit.py`) | `0` | `0` | PASS |
| Tier-1 Warnings (`forensic_audit.py`) | `0` | `0` | PASS |
| Strict ISO timestamp monotonicity (`B1-B320`) | `320/320` | `320/320` | PASS |
| Scene Header `HH:MM` vs ISO timestamp sync | `1` (`B252`) | `0` | **PASS** |
| Gregorian Calendar weekday/date mismatches (`Nov 12, 2074 - Feb 13, 2075`) | Systemic `+1` drift (`B96-B320`) | `0` | **PASS** |
| Em-dashes / En-dashes in `beats.jsonl`, Fountain & `world_state.json` | `0` / `0` (`4` in WS) | `0` / `0` | **PASS** |
| `\bPERMA\b` leaks | `0` | `0` | PASS |
| `clean_script` vs stripped `screenplay_beat.script` sync | `320/320` | `320/320` | PASS |
| Active triggers in `world_state.json` | `[]` (`14` expired) | `[]` (`14` expired) | PASS |
| Adult 22+ content firewall / zero minor sexualization | `1` misphrasing (`B243`) | `0` violations | **PASS** |

---

## 3. Summary of Surgical Repairs Across All Five Seasons

### A. Cross-Season Systemic & Canon Invariant Repairs
1. **Systemic Gregorian Calendar Alignment (`B96`, `B102`, `B109`, `B112-B320`, plus `world_state.json`)**: Starting in Beat 96 (`"Sunday, December eighth"` for Saturday, Dec 8, 2074) and Beat 112 (`"Saturday, December seventh"` for Friday, Dec 7, 2074), prose weekdays across Seasons 2-5 had drifted uniformly `+1` day ahead of the true 2074-2075 Gregorian calendar while ISO dates remained anchored to fixed dates (Christmas Eve Mon Dec 24, New Year's Eve Mon Dec 31, New Year's Day Tue Jan 1, Wed Jan 2, Tue Jan 15, Sat Jan 19, Sat Feb 9, Wed Feb 13). Re-aligned every drifted weekday label back `-1` day across Beats 96-320 and `world_state.json` while preserving all valid historical anchors (Nov 17 `"Saturday's open-source liberation firmware"` in B114/B116/B123, Sun Dec 9 `"before dawn Sunday"` in B143, Mon Jan 21 `"Keep Monday clear"` in B254, and Nov 19 `"noon Monday"` in B316/B320).
2. **Winnie Kwok's Brass Tuning Fork Age (`B212`, `B221`, `B223`, `B228`, `B242`, `B250`, `B251`, `B254`, `world_state.json`)**: Because Pier Four's foundry cast the fork when 26-year-old Winnie turned six (~2055), the artifact is **twenty years old**, not `"six-year-old"`. Retitled B212 to *The Sixth-Birthday Tuning Fork* and updated all object descriptors to `"twenty-year-old brass [tuning] fork"`.
3. **Sun-Earth L1 vs. L2 Solar-Shade Astrophysics (`B256`, `B257`, `B284`, `B285`, `B313`)**: Resolved the orbital mechanics impossibility of solar-shade louvers stationed anti-sunward at Sun-Earth L2 attempting to shadow Earth. Clarified consistently that the Zero-Light Continuity Ark hides anti-sunward at **Sun-Earth L2** inside Earth's **antumbral eclipse corridor** (replacing impossible `"12,000-km-wide total umbral shadow cone"`, as Earth's umbra tapers to a point at 1.381M km) while commanding the 120-km solar-shade louver array stationed sunward at **Sun-Earth L1**.
4. **Deep-Space Round-Trip Light-Lag & Planetary Time-Zone Realism (`B272-B279`, `B284`, `B299`, `B301`, `B313`, `B318`)**: Converted one-way pauses in live two-way deep-space exchanges into physically exact round-trip delays (`0.24s` RT in B272; `3.7s` OW / `7.5s` RT at 1.115M km from L2 in B273-274; `3.2s` RT at 470k km in B277-278; `3s` OW / `6s` RT at 880k km in B279; `9.2s` RT at 1.38M km in B284; `10s` RT at 1.5M km in B301; `15s` L2->L1->Earth->L2 loop in B313; `5s` deep-space lag in B318). Differentiated local day/night across Earth's 14 time zones & Svalbard February Polar Night across B272, B284, B299, B301, and B313.

### B. Season 1 Repairs (Beats 1-64)
- **Epistemic Fog-of-War (MMB) Fixes**:
  - **B1**: Removed Jun-Ho's premature `"before dawn"` timing for Pier 11's drop before Sora decodes hunter chatter in B10.
  - **B10 -> B12**: Added the Lot 44-B cross-link (`Maritime Zoning Variance 44-B`, Nov 14, 2071, Pier 11 piling payroll sheets) to Sora's B10 Spire 14 decode so Rina's B12 request to Nadia is 100% earned.
  - **B18 & B19**: Removed Tomo's premature knowledge of Shinkai's spine-broadcast plan (`"drag Winnie back up to Spire Fourteen forever!"`) and Sector 6 `"level four behind dead kelp glass"` (`"Check the upper glass for a hidden lamp"`).
  - **B22, B23, B40, B51 (& B12 inline note / WS)**: Eliminated the `"Retired Surveyor Yip"` epistemic leak across all occurrences (`"her retired harbor surveyor"` / `"the surveyor's carbon sheets"`) and removed Nadia's B23 leak of Tomo's name (`"You Mid-Tier fixers"`).
  - **B25 -> B26**: Introduced Rina's name in B25 so Haruka knows `"Miss Sato"`, and removed Haruka's premature B26 knowledge of Nadia's `"carbon paper"`.
  - **B28 -> B32**: Grounded Senior Orbital Auditor Takeshi Mori's Sunday certification inside Haruka's B28 speech, earning Darius's B28 `"Sunday"` and Rina's B32 `"Sunday clock"`.
  - **B34**: Removed PI leak of Nadia's home address (`"Residential Tower Nineteen"` -> `"your own apartment"`).
- **Clock, Sandglass, Props & Action Continuity**:
  - **B7, B8->B9, B10, B11**: Fixed quartz size (`thumb-sized` -> `palm-length`), Sora's B8 location (`stay down here on the bench`), B9 elapsed math (`Last night` + `FIVE HOURS LATER` before Jun-Ho's knock), B10 storefront ownership (`Jun-Ho's laundry storefront`), and B11 primer count (`matching primers your techs swept off that shrine roof`) + tightened B11/B12 crossing timestamps (`11:43`/`11:47`).
  - **B13 & B14**: Fixed B13 deadbolt/fluorescent ordering contradiction (Darius locks & dims after Rina's order); aligned B14 `location_id` to `loc_parks_clinic_storefront` and restored Rina's spoken PI order ahead of `TEN MINUTES LATER`.
  - **B15-B18**: Anchored Pier 4/Red Lantern high-tide crest cleanly (`B15 20:45`, `B16 21:00`, `B17 23:35` + 40m = `00:15` B18); fixed B17 20-resident tally overstatement and `"above the cloud mist"` -> `"up on Mid-Tier walkways"`.
  - **B26**: Preserved Tomo's bronze plumb-line custody for B51 by weighting the 40kV transformer wire with `"a heavy steel rail-bolt"`.
  - **B28-B32, B36-B41, B44-B51**: Added `THREE HOURS LATER` calibration transition in B28; aligned B31 sonic boom (`Two and a half hours later`) with B32's `"forty minutes ago"`; fixed B36 72-hour calendar math (`Sunday afternoon`, cut in half = `Saturday before dawn`); tightened continuous ambush/heist/barge timestamps (`B22`, `B24`, `B26-27`, `B29-30`, `B37`, `B39-41`, `B45-51`).
  - **B53-B64**: Re-indexed Madam Kwok's 10-minute tidal glass cleanly (`23:54` -> `23:55` ["nine minutes"] -> `00:00` ["Four minutes"] -> `00:03:20` ["Forty seconds"] -> `00:03:50` cuff drop -> `00:04:30`/`00:05:00`/`00:08:00`); fixed B54 PI typo (` , "` -> `!"`); trimmed Tomo's 4x redundant B57 echo; fixed B62 `"Saturday afternoon before dawn"` -> `"Saturday morning before dawn"`; aligned B63/B64 (`05:35`/`06:15`) to match B65's `08:15` `"Two hours later"` exactly.

### C. Season 2 Repairs (Beats 65-128)
- **Epistemic Fog-of-War & Spatial Presence**:
  - **B79**: Reassigned Tomo's impossible mind-reading readout (`"thirty meters east... one lone pair of footsteps"`) to Rina whispering with her palm on the steel strut.
  - **B80**: Removed Rina's premature knowledge of `"Detention Cell Zero-Two"` / `"forty-minute pulmonary check"`; had Haruka speak `"Rina Sato"` so Kuroda grounds the unrevoked 2067 Sato key.
  - **B100**: Removed Takahashi's solitary-lockup epistemic leaks of Mori's same-day pension dismissal, tomorrow's Mid-Tier basement meet, and `"your bay mechanic"`.
  - **B124 & B125**: Eliminated Nadia's Floor-40 vs. sub-basement bilocation (`"from the sub-basement express lift corridor"`), changed Sora's audio-only `"Look at Rina's collar, Doc!"` -> `"Read this telemetry on channel nine, Doc!"`, and added Jun-Ho hurrying down the catwalk ladder behind Nadia & Cheung before checking Rina's pulse in B125.
  - **B127 & B128**: Fixed B127 Jun-Ho/Tomo/Mei-Ling walking down from Walkway 9 when already waiting on Pier Four; removed Rina's B128 epistemic leak (`"whose dead twenty sixty-seven callsign"` -> `"who just hit your screen from Tokyo Bay!"`).
- **Clocks, Physics, Tallies & Props**:
  - **B65, B67-B71**: Fixed harness tally (`five` -> `six`), `"first time since Tuesday"` -> `"three nights running since Saturday"`, B67 `"seven Pier Eleven dockworker names"` -> `"seven Pier Eleven Variance Forty-Four-B names"`, B68-B70 rail-window timestamps, and B71 pirated-bridge duration (`four straight years` -> `two straight winters`).
  - **B76-B77, B81, B86, B88, B90-B93**: Fixed B77 chronological inversion (Rina's 20-min order first, then `TWENTY MINUTES LATER`) & climb math (`Ninety` -> `Sixty-five minutes`); aligned B81 (`Twenty-Eight Minutes`), B86 (`all six of us`), B88 (`eighty minutes`), B90-B92 shuttle countdown (`Twenty-two minutes`, `17:04`/`17:05`) & B92 sea-level Pier Nine altitude; fixed B93 Madam Kwok cuff duration.
  - **B102-B112, B115, B117-B124**: Fixed B102 surgical timeline (`Ten days`), B103 `bronze` sounding line, B104-B105 100-min underwater freeze (`23:58` -> `00:20`), B106 `"young man's wrist"` / `"Easy, friend"`, B108 timestamp (`23:12`) + drysuit hood re-zip, B111 breach-clock collision (`17:20`, `"finish feeding the last of"`, `"heavy static"`), B112 `seventy-eight floors`, B115 `21:20`, merged B117 duplicate `DARIUS (CONT'D)`, fixed B118 `"Twenty-two hours later"`, and compressed B120-B124 climax timestamps cleanly (`23:44` -> `23:46` -> `23:52` -> `23:58:45` -> `23:59:30`).

### D. Season 3 Repairs (Beats 129-192)
- **Epistemic Leaks, Phantom Character & Ultimatum Paradox**:
  - **B152**: Cut Sora's epistemic leak announcing Mori's 2067 burial sheet inside the closed grey locker behind Taro's elbow before Taro reveals it.
  - **B154 & B157**: Replaced the phantom/teleporting `"Uncle Wai's deckhand"` aboard *Chidori* with Pilot **Koji Murata's** grazed wool shoulder across all lines.
  - **B158-B160**: Resolved the impossible 22-hour ultimatum paradox by aligning Kurokawa's Kowloon rail-lock to **Sunday afternoon, December 23** (96h/95h), right after Rina's Sunday noon Dec 23 Odaiba deadline.
  - **B166**: Removed the duplicate back-to-back prophetic `DARIUS` block leaking Tsukiji billboards, exact 12 coats, typhoon siren, and exit tram.
  - **B179**: Removed Sora's premature knowledge of exact `six` Floor-79 guards 70 minutes before scanning them at Floor 68, and corrected Haruka's ascent time (`Two hours to Floor Seventy-Nine`).
- **Clocks, Solstice, Time Zones, Tallies & Altitude**:
  - **B129, B131, B135, B137-B146, B148-B149, B153-B157**: Standardized Tokyo throttle (`65%` in B129), fixed B131 Haruka's morning clock (`eight o'clock`) & `Four years before Pier Eleven` (`2071 - 2067`), fixed B135 `UTC` -> `JST`, B139 `Five and a half hours`, B140 `02:14`, B144/B172 wrist tally conflations (`412k` Kowloon + `2M` across Osaka, Manila, Singapore), B148 `Fifty-five` hours + merged duplicate `DARIUS` block, B149 merged duplicate `KENZO` block, and compressed B135/B137-138/B143-146/B153-157/B163/B178-179/B183 action-freeze timestamps.
  - **B164-B165**: Fixed Winter Solstice `18:45` dusk impossibility in Tokyo by shifting B164 to `16:45` (`04:45 PM`) and B165 to `17:30`.
  - **B167-B170**: Aligned Tsukiji arrival (`10:46` -> `10:52` -> `10:58` -> `11:05`), fixing Tomo's `"twenty-two minutes"` to `11:08`, the 35-min steaming hojicha tea, and Tanabe's `"NOW!"` lunge.
  - **B173-B176, B182, B186-B192**: Fixed B173 `Thirty-seven hours`, B174 `Fifty` hours, B176/B182 `twenty-eight-hour` countdown, B186-B188 (`23:49` -> `23:51` -> `23:58:30`, `"will bleed"`, Tanabe `"over an hour ago"`, `"Eight minutes to midnight!"`), B190 Uncle Wai cast-off (`An hour and a quarter`), and B192 `Sixty Thousand` -> `Thirty-Six Thousand Kilometers`.

### E. Season 4 Repairs (Beats 193-256)
- **Epistemic Leaks, Age Firewall & Roster/Teleportation Fixes**:
  - **B194, B197, B208, B221, B231, B240, B256**: Removed premature `Kestrel-Zero-Four` (B194), Dec 29 forfeiture manifest before Sora's display (B197), `Lindholm` before Winnie speaks (B208), restored Winnie's VHF whisper before Rina names her (B221), removed premature `Sovereign Accord` & aligned `120 marines` -> `twenty elite Orbital Guard` (B231), removed premature `"six silver"` drone count (B240), and removed premature `"encrypted root voice-print"` (B256).
  - **B243 (Critical Adult Firewall Fix)**: Changed `"a thirteen-year-old ghost"` (referring to 40+ Senior Rigger Ingrid Lindholm, dead 13 years since 2062) to **`"a ghost thirteen years dead"`** in both Hsu's and Lindholm's lines.
  - **B209-B210, B246, B253**: Eliminated double freight-lift arrival of Kuroda & Jun-Ho and impossible 25-min collar casting (B209 radio from lower dock with pre-cast backup collar -> single arrival in B210); accounted for the 6 North Spoke marines in B246; fixed Uncle Wai's 29-min 2,000-km Tokyo->Kowloon teleportation (`"just cast off Harumi pushing Red Cormorant full-throttle south for Pier Four!"`) and added Aether-Two's hydrazine refuel in B253.
- **Orbital Physics, Spin-G & Clocks**:
  - **B196-B201, B207, B213-B220, B222, B224-B227, B230, B232, B235-B236, B240, B243-B252**: Tightened B196-197 before `14:00` (`13:20`/`13:22`) and B200 (`19:20`); fixed B207 `seven days`; fixed B213 (`04:46:30`, 90s EMP window) & B214-215 rocket burn (`6 minutes` to `04:54`, `"high-orbit transfer insertion"`); fixed B218-219 intercept physics (`50 km` at 200 m/s = `4 min`, `09:44`); fixed B222 zero-G non-rotating axle & B226 `0.6-G` deck; tightened B225-226 (`08:42`/`08:43`) and synced Clause 99 purge queue to Sovereign Accord's docking (B224/B230); fixed B232 `"before tonight"`, B235 `11:16` (17 seconds, not 17 minutes), B240 `"two nights ago"`, B243/245/248 docking ETAs, B247 bomb fuse (`10:54`), B249-251 20-min countdown to `12:00` exact (`11:40` -> `11:48` -> `11:53`), and standardized B252 header to `NOON (12:00 PM)`.

### F. Season 5 Repairs (Beats 257-320)
- **Epistemic Leaks, Continuity & Lore Sync**:
  - **B257 & B298**: Removed Rina's premature knowledge of `"Annex-Zero"` (B257) and grounded `"Clause Nine"` via Dr. Emil Novak sliding the 2051 Charter index card onto Seat Nine's console (B298).
  - **B279-B280**: Fixed S4->S5 lore retcon on Ingrid Lindholm (`failed harbor physicals` -> `sixty-two North Pacific tether-snap death certificate`).
  - **B301 & B306**: Removed Uncle Wai's simultaneous Harumi Pier teleportation while standing on Pier Four (B301); added missing 9th Archival House **`Singapore-Old`** (B306).
  - **B318**: Fixed Uncle Wai claiming Darius painted the loft `"last Tuesday while you were hiding behind the Moon"` -> `"before you two even launched, and Mei-Ling finished airing out while you were behind the Moon!"` and fixed `"harbour"` -> `"harbor"`.
- **Countdown, Transit Physics & Elapsed-Time Fixes**:
  - **B262, B284, B288, B296**: Fixed +1-day countdown errors to `2075-02-09T00:00:00Z` (`Four full days`, `five days`, `four days`, `just over two days`).
  - **B263, B279, B287, B303, B308, B316, B319**: Unfroze `"nine weeks ago"` across 22 calendar days (`Ten weeks` -> `eleven weeks` -> `Twelve weeks` -> `Three months` / `thirteen weeks`).
  - **B261-B264, B268-B272, B274-B275, B282-B283, B287, B294, B298-B300, B305-B309, B314-B315**: Fixed B261 50-min `"60-second ultimatum"` (`17:31`), B262/B272/B283 pulsed 0.1g + coast `ten and a half days` / `Five days`, B263 `"morning harbor tide"`, B264 ferry ticket custody/date (`seven winters until you finally laid it down in Harumi this month`), B268 emerald rail catapult boost, B269-271 departure countdowns aligned to `09:00`, B274 `"Two decades ago"`, B275 `two kilometers per second`, B282 11-min leak (`09:10`), B287 `six thousand kilometers off`, B294 `"Eight days ago"`, B298-299 12h clock (`23:05`), B305 30-sec drone dive (`22:31`), B306 Haruka `"Fifty-three minutes"`, B308 unique title *Ninety-Nine Point One* + `23:43` (fixing 8-min vacuum purge freeze into B309 `23:44`), and B314-B315 stripped Ark-refueled high-G 60-hour fast-return burn.

---

## 4. Clean-Gold Bundle Artifacts

All immutable Clean-Gold artifacts are sealed under `/mnt/nvme/emobench/humaneness-long/longform-storytree/benchmarks/25_rain_on_kowloon_arc/clean_gold/`:
- `clean_gold_story.txt` (`200,367` words | `~266,488` tokens | SHA-256 `4c6d6d185f8065e63434986a5073592fa9e2142ae5dbb15d47c4e937b51cb71e`)
- `clean_gold_units.json` (`320` indexed beat units)
- `clean_gold_meta.json` (`audit_status: "CLEAN_GOLD_VERIFIED"`)
- `clean_gold_audit_report.md` (this report)
