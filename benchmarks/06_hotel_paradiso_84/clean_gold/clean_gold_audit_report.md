# Gate-0 Clean-Gold Plausibility & Dual-Ledger Continuity Audit Report: `06_hotel_paradiso_84`

## 1. Executive Summary & Clean-Gold Seal

- **World ID:** `06_hotel_paradiso_84` (*Hotel Paradiso '84: The Polaroid Wall*)
- **Format / Cohort:** 5-Season Interactive RPG Rollout (`rpg_batch1`), Dual-Ledger Enabled (`is_dual_ledger: true`)
- **Scope Audited:** 100% verbatim read of all **320 beats** across **Seasons 1–5** (`FULL_SCREENPLAY.fountain`, 14,293 lines, plus `beats.jsonl` and `world_state.json`)
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `7aa9500b6f1e7af3b56b3c63b131f6366ce32f32b4b99e4971317e1529a6e333`
- **Clean-Gold Size:** `320` units | `173,700` total words (`131,506` visible screenplay words) | `~231,021` estimated tokens
- **Tier-1 Forensic Audit (`rpg_pipeline/forensic_audit.py`):** `hard_issues=0`, `warnings=0`, `em_dashes=0`, `perma_mentions=0`, `active_trigs=[]`, `expired_triggers=23`, word counts strictly within `[180, 800]`
- **Extended Leakage Scan (`benchmark_suite.schema.extended_leakage_scan`):** `0` hits
- **Canonical Anomaly Ledger Integrity:** `324/324` entries intact (`anom_01` through `anom_324`, `0` gaps, `0` duplicates, `0` `beat_observed != beat_id` mismatches; `316` active diegetic anomalies + `8` `ZERO_ANOMALY_BASELINE` entries)
- **Unintended Defects Found & Surgically Repaired:** **19 distinct unintended defect groups** (`70` targeted text patches across `beats.jsonl` + `13` beats stripped of raw markdown `**` formatting + `world_state.json` sync), followed by full `FULL_SCREENPLAY.fountain` re-export.

---

## 2. Six-Axis Gate-0 Audit Assessment

| Gate-0 Axis | Post-Repair Verdict | Summary |
|---|---|---|
| **1. Epistemic Fog-of-War (M2)** | **PASS** | Grounded Carmen's Beat 9 Vienna minor-sixth blotter cue directly in Beat 3; eliminated the premature Beat 90 `Marco Bellini` surname spoiler (2 months ahead of the Beat 209 Zurich twelfth-clock identity reveal). |
| **2. Timeline, Calendar & 1984/85 Physics** | **PASS** | Verified real 1984–1985 calendar weekdays across all 320 beats, transatlantic UTC/CET/EST time offsets (Zermatt/Caribbean & Vienna/Isla Paradiso), Concorde & Falcon 20 flight durations, zero modern anachronisms. Fixed `22:15 PM` typo (Beat 76), rope-up clock math (Beat 105), Beatrice's liberation year (Beat 147), Sir Nigel's 1974-to-1984 bridge (Beat 274), and February `Nine months` -> `Seven months` math (Beats 305, 314, 316). |
| **3. Object Custody, Names, Ages & Quantitative Math** | **PASS** | Unified MI6 officer `Graham Pemberton` -> `Alistair Pemberton` across Season 1 (16 beats), `SIMONE LAURENT` -> `SIMONE DEVERAUX` (Beats 130, 136), `Katrin Volkov` -> `Nadia Volkov` (Beats 64–66), `Claude Vermeer` -> `Pieter Vermeer` (Beat 226), `Deputy Director Hargrave` -> `Under-Secretary Hollis` (Beat 250), Nadia's KGB rank -> `Major` (Beats 154, 177), Oliver Bramwell age `38` -> `36` (Beat 116), Esteban Castellanos age `40` -> `48` (Beat 134), SS Elysium tonnage `20,000` -> `68,000` (Beats 187–188), Winch House headcount (Beat 102), flare pistol custody (Beat 38), `Albatros` launch location/class (Beats 243, 247), and verbatim 1983 Vienna Opera Toast consistency (Beats 267, 287 -> Beat 255). |
| **4. Emotional & Social Plausibility** | **PASS** | Character motivations, four-agency pragmatic alliances, slow-burn adult romance (Carmen/Marco, charged sparring with Nadia), and wholesome childcare-pavilion firewall (zero minors in adult/spy/violent scenes) hold cleanly from Beat 1 to Beat 320. Fixed Sofia's sibling-age phrasing (`when we were twelve` -> `when he was twelve`, Beat 249) and Rome studio wording (`reopening` -> `opening`, Beat 315). |
| **5. Dual-Ledger Anomaly Hygiene** | **PASS** | All 324 canonical diegetic anomalies (`anom_01..324`) verified intact with concrete physical tells and diegetic causes; zero intentional glitches accidentally erased. |
| **6. Zero-Tolerance Hygiene** | **PASS** | Zero em-dashes (`—`), zero en-dashes (`–`), zero `PERMA`, zero `extended_leakage_scan` hits. Stripped all diegetic TV/RPG meta-leakage (`Season One`, `Season 3`, `four/five seasons` in spoken dialogue/narration/moves, `[LATERAL]` and `[FAST-FORWARD:]` tags leaked into `clean_script`, and raw markdown `**` bold markers across 13 beats). |

---

## 3. Unintended Defects Found & Surgically Repaired (19 Groups)

1. **D01 — Cross-Season First-Name Drift (`Graham Pemberton` -> `Alistair Pemberton`)** — *Beats 8, 16, 17, 22, 29, 31, 32, 33, 44, 47, 48, 56, 57, 58, 60, 61 + `world_state.json`*
   - MI6 officer Pemberton was called `Graham Pemberton` in Season 1 (16 beats) and `Alistair Pemberton` across Seasons 3–5 (75+ beats). Unified all Season 1 mentions to `Alistair Pemberton`.
2. **D02 — M2 Omniscience / Early Surname Spoiler (`Marco Bellini` -> `Marco Santoro`)** — *Beat 90*
   - Marco operates under cover surname `Marco Santoro` throughout Seasons 1–3 (Beats 7–172); his real Italian Navy identity (`Tenente di Vascello Marco Bellini`) is only unlocked inside Veldman's twelfth chronometer in Zurich at Beat 209 (Jan 8, 1985). Beat 90 (Nov 17, 1984) prematurely leaked `Marco Bellini` in Roger Whitaker's and Carmen's dialogue (despite Whitaker calling him `Santoro` again in Beat 111). Repaired to `Marco Santoro`.
3. **D03 — Surname Drift (`SIMONE LAURENT` -> `SIMONE DEVERAUX`)** — *Beats 130, 136*
   - Cabaret headliner Simone Deveraux accidentally shifted to `SIMONE LAURENT` in Beats 130 and 136. Repaired to `SIMONE DEVERAUX`.
4. **D04 — Alias/Real-Name Mashup (`Katrin Volkov` -> `Nadia Volkov`)** — *Beats 64, 65, 66*
   - Nadia Volkov's Vienna cover alias is `Katrin Gruber`; Beats 64–66 inadvertently blended them into `Katrin Volkov`. Repaired to `Nadia Volkov`.
5. **D05 — First-Name Drift (`Rear Admiral Claude Vermeer` -> `Rear Admiral Pieter Vermeer`)** — *Beat 226*
   - Unified Beat 226 (`Claude Vermeer`) to match Beats 248 and 250 (`Pieter Vermeer`).
6. **D06 — Whitehall Mole Name Drift (`Deputy Director Hargrave` -> `Under-Secretary Hollis`)** — *Beat 250*
   - Pemberton's Whitehall Bankhaus mole was established as `Under-Secretary Hollis` in Beats 229 and 238, then mutated to `Deputy Director Hargrave` in Beat 250's resignation letter. Unified to `Under-Secretary Hollis`.
7. **D07 — KGB Rank Unification for Nadia Volkov (`Colonel` -> `Major`)** — *Beats 154, 177*
   - Reconciled Beats 154 & 177 (`Colonel`) with Beats 164 & 173 (`Major`) and Beat 264 (where Nadia refers to superior `"no grey colonel in Moscow"`). Unified to `Major`.
8. **D08 — Age Contradiction: Oliver Bramwell (`Thirty-eight` -> `Thirty-six`)** — *Beat 116*
   - Beats 64–65 explicitly establish Bramwell as a `thirty-six-year-old` mirror of Roger Whitaker (51) circa 1969 (`51 - 15 = 36`). Beat 116 said `Thirty-eight years old`. Repaired to `Thirty-six years old`.
9. **D09 — Age Contradiction: Dr. Esteban Castellanos (`forty-year-old` -> `forty-eight-year-old`)** — *Beat 134*
   - Reconciled Beat 134 (`forty-year-old`) with Beat 151 and `world_state.json` (`48`).
10. **D10 — Sibling Age Implication (`when we were twelve` -> `when he was twelve`)** — *Beat 249*
    - Sofia Bellini is Marco's younger sister (3–4 years younger, not a twin). Repaired `when we were twelve` to `when he was twelve`.
11. **D11 — Epistemic Grounding of Beat 9 Vienna Waltz Blotter Cue** — *Beat 3*
    - Grounded the penciled blotter cue (`'Oct 83 Vienna waltz - minor-6th - Simone'`) directly in Beat 3 so Carmen's Beat 9 move (`"the minor-sixth Vienna waltz chord progression I spotted on Beatrice's blotter"`) has zero epistemic leap.
12. **D12 — Season 1 Time, Custody & Role Slips** — *Beats 14, 38, 48*
    - Beat 14: Avi's `"in thirty-six hours"` (only 6 hours after Beat 1) -> `"in one afternoon"`.
    - Beat 38: `"Ramon's brass flare pistol"` (Lidia gave Carmen the flare pistol in Beat 34) -> `"a reloaded brass flare pistol"`.
    - Beat 48: `"two Miami insurance investigators"` (only Carmen is a Miami adjuster; Lidia is a Mexico City cardiologist, Elena is a rescued guest) -> `"one fearless Miami insurance investigator, and Elena Lindstrom"`.
13. **D13 — Season 2 Clock Format, Headcount & Rope-Up Arithmetic** — *Beats 76, 102, 105*
    - Beat 76: `22:15 PM SHARP.` -> `22:15 SHARP.`
    - Beat 102: `"Nine frosted figures pour in behind LUKAS REINHARDT's"` (9 total including Lukas) -> `"Eight frosted figures pour in behind LUKAS REINHARDT's"`.
    - Beat 105 (`01:40 AM`): `"two-forty-five sharp... Forty minutes to rest"` -> `"two-thirty sharp... Forty-five minutes to rest"` (matching Beat 106 at `02:25 AM` `"rope-up in five minutes"` = `02:30 AM`).
14. **D14 — Ship Tonnage Contradiction (`twenty-thousand-ton` -> `sixty-eight-thousand-ton`)** — *Beats 187, 188*
    - Restored SS Elysium's consistent `68,000 GRT` (`sixty-eight-thousand-ton`) displacement across Beats 187–188.
15. **D15 — Historical Timeline, Vessel & Profession Consistency** — *Beats 147, 243, 247, 251, 274, 315*
    - Beat 147: Beatrice `"I broke free in 1982."` -> `"I started hiding pencil dates in 1979, and broke free for good this July."`
    - Beats 243 & 247: Fixed `Albatros` (Mendoza's wooden launch already anchored outside Villa Calypso's cliff) being misdescribed as a distant `"Spanish cutter"` 14 minutes out.
    - Beat 251: `"Dr. Halvorsen's original 1974 island structural folios"` -> `"the hotel's original 1974 island structural folios"` (Astrid did not learn of the 1974 bedrock pit until Beat 254).
    - Beat 274: Bridged Sir Nigel Ashworth's April 1974 Cowes/Zurich origin with his April 1984 Nassau re-calibration disappearance from Beats 265 & 271.
    - Beat 315: Sofia `"reopening my portrait studio in Rome"` -> `"opening my photography studio in Rome"` (matching her Naval Acoustic Engineer background and Beat 317's `"new studio"`).
16. **D16 — Verbatim 1983 Vienna Opera Toast Alignment** — *Beats 267, 287*
    - Aligned Carmen's Beat 267 "verbatim" recitation and Simone's Beat 287 cable echo to match Simone's exact November 1983 Box Four toast established in Beat 255 (`"To the third act of Tosca and the quiet men who keep Europe's ledgers dry, Baron!"`).
17. **D17 — February 1985 Month-Count Arithmetic (`Nine months` -> `Seven months`)** — *Beats 305, 314, 316*
    - Beat 1 is July 12, 1984. Beats 305, 314, 316 occur on February 6, 1985 (**seven months** later), followed two months later by April 12, 1985 in Beats 318 & 320 (**nine months to the day**). Repaired Beats 305, 314, 316 to `Seven months`.
18. **D18 — Zero-Tolerance Diegetic Meta-Leakage Removal** — *Beats 61, 128, 131, 133, 136, 139, 141, 142, 155, 159, 169, 174, 256, 260, 300, 301, 305, 312, 316, 319, 320*
    - Replaced in-world references to `"Season One"`, `"Season 3"`, `"four seasons"`, `"five seasons"` with diegetic phrasing (`"seven months"`, `"nine months"`, `"eleven years"`, `"whole transatlantic coalition/family"`).
    - Stripped `[LATERAL] ` and `[FAST-FORWARD: ...]` RPG tags leaked into `clean_script` across 10 Season 3 beats.
19. **D19 — Raw Markdown Bold Cleanup** — *Beats 114, 115, 123, 126, 127, 128, 293, 295, 298, 301, 302, 303, 304*
    - Stripped raw markdown `**...**` formatting from `clean_script` and synced `world_state.json` (`npc_halvorsen` age `49` matching Beat 52).

---

## 4. Dual-Ledger Canonical Anomaly Ledger Stats & Top 20 Negative-Control Candidates

### Ledger Integrity Summary
- **Total Canonical Entries:** `324` (`anom_01` through `anom_324`) across all `320` beats (`4` beats log 2 anomalies each; `316` beats log 1 entry each).
- **Active Diegetic Anomalies:** `316` entries (`Beats 1–312`).
- **Post-Resolution Clean Baselines:** `8` `ZERO_ANOMALY_BASELINE` entries (`anom_317` through `anom_324`, `Beats 313–320`), verifying 0.00 Hz clean physical continuity after transatlantic twin-bell disarmament.
- **Numbering & Indexing Check:** Sequential `1..324`, `0` missing IDs, `0` duplicate IDs, `0` `beat_observed != beat_id` mismatches.

### Top 20 Candidate Negative-Control Anomalies (`CANONICAL_ANOMALY_LEDGER`)
Downstream MMB-48 corruption auditors and benchmark evaluators MUST treat these intentional, diegetically logged anomalies as **negative controls** (valid canon, NOT mental-model breakdowns):

| # | Beat | Anomaly ID | Ledger Type | Intentional Discrepancy & Concrete Diegetic Cause |
|---|---|---|---|---|
| 1 | 001 | `anom_01_marco_wrist` | `security_reset_discrepancy` | Marco's Wednesday coral wrist scrape vanished overnight with a 0.4s micro-lag; caused by Operations' emergency polymer patch/rollback after Lindholm's reef drowning (and Marco's subdermal spoof coil). |
| 2 | 001 | `anom_02_ramon_lindstrom_slip` | `magnetic_print_through` | Bartender Ramon serves a dry rum sour for vanished July 1983 guest Mrs. Lindstrom while denying anyone by that name exists; caused by humid ribbon wear + MI6's 1983 splice. |
| 3 | 002 | `anom_03_polaroid_watch_flip` | `polaroid_wall_swap` | Henrik Lindholm's lobby departure Polaroid shows his gold watch on his right wrist (left at dinner); caused by Operations printing a horizontally flipped arrival negative. |
| 4 | 002 | `anom_04_cia_oilrig_cue` | `agency_acoustic_override` | Marco snaps rigid on Devon's "Corpus Christi rig pressure" cue and reports salvage in dead telemetry cadence; caused by Langley's vocal trigger spliced onto his left-ear telemetry coil. |
| 5 | 006 | `anom_09_marco_track_four_collision` | `planted_glitch_acoustic_collision` | Carmen humming the bar-chime pitch triggers Marco's KGB Track Four sleeper override ("standby for Katrin") and exposes braided copper under his forearm seam; caused by KGB's unlogged left-ear splice. |
| 6 | 009 | `anom_12_simone_vienna_toast_live` | `planted_glitch_fired` | Simone locks into crystalline 1983 Vienna posture on the minor-sixth chord + 14.2 kHz whistle, reciting Box Three's opera toast before emotional vertigo; caused by Mossad's optical-iris trigger. |
| 7 | 014 | `anom_17_thursday_2340_sprinkler_dip` | `security_reset_power_shunt` | At exactly 23:40 Thursday, all flamingo sprinklers cut out for 4 minutes while lights dip and a 60-cycle hum rises; caused by Operations shunting voltage to subterranean Console Three. |
| 8 | 032 | `anom_36_lindholm_replacement_and_lindstrom` | `protocol_zero_and_replacement_host_deployment` | A smiling Henrik Lindholm steps off the Consortium launch wearing his watch on the wrong right wrist with a 0.5s blink lag; caused by Zurich fabricating a replacement synthetic host from the reversed photo. |
| 9 | 064 | `anom_68_younger_whitaker_mirror_and_alpine_polaroid` | `season2_synthetic_duplicate_and_preexposed_polaroid` | Oliver Bramwell arrives as a 36-year-old 1969 mirror of 51-year-old Roger Whitaker with a 0.4s blink lag and pre-exposed snow-hotel Polaroid; caused by Moscow's Directorate K copying Reel 19. |
| 10 | 066 | `anom_70_440hz_flash_alpine_header_leak` | `harmonic_optical_calibration_bleed` | Combining 440 Hz bell chime + SX-70 flash pins Bramwell's pupils for 3.5s, leaking `2,140m Matterhorn North Spur` and `Avalanche Siren Channel Nine`; caused by Astrid's Bern shutter calibration interface. |
| 11 | 070 | `anom_74_forged_frame07_werner_kraus_shadow` | `alpine_polaroid_wall_composite_forgery` | Zermatt Frame 07 shows Dr. Werner Kraus's Matterhorn shadow running west-to-east while breath frosts beside gloveless bellhops; caused by Edelweiss's composite darkroom forgery after his abduction. |
| 12 | 071 | `anom_75_colette_chamonix_1981_barometer_glitch` | `dgse_barometric_trigger_and_avalanche_reset_reveal` | Concierge Colette freezes over verbena tea reciting a 1981 Chamonix frost bulletin; caused by DGSE's quartz micro-barometer concealed inside her silver edelweiss brooch. |
| 13 | 076 | `anom_80_2215_avalanche_siren_freeze_and_dual_roger_sighting` | `alpine_security_reset_blackout_cycle` | At 22:15 sharp, the avalanche siren freezes courtyard ski hosts and stops the gondola while real Whitaker walks the hydro hatch above synthetic Bramwell; caused by Edelweiss's nightly 4-minute hydro-shunt reset. |
| 14 | 080 | `anom_84_daylight_siren_override_and_edelweiss00_carmen_twin` | `manual_daylight_reset_override_and_protagonist_synthetic_double` | Zermatt's avalanche siren wails illegally at 09:26 AM as Whitaker unveils `EDELWEISS-00` (Clara), an exact 0.4s-lag synthetic twin of Carmen Delgado built from stolen suite audio/Polaroids. |
| 15 | 126 | `anom_130_orpheus01_1974_m00_hub_discrepancy` | `forensic_serial_stamp_and_architect_blink_lag` | Gold `ORPHEUS-01` bears factory stamp `M-00 / JUNE 1974` (4 years before Astrid's 1978 Zurich lab) and triggers an unmistakable 0.2s blink lag in Astrid herself; caused by her hidden origin as Host Zero. |
| 16 | 133 | `anom_137_valerie_sapphire_brooch_1974_manila_planted_glitch` | `440hz_planted_glitch_and_optical_lapel_sensor` | A 440 Hz crystal coupe chime flashes croupier Valerie's sapphire brooch emerald and makes the Lyon-born woman recite `Drydock Four, Manila harbor`; caused by Pelagic's 1974 keel telemetry bleed. |
| 17 | 138 | `anom_142_midnight_foghorn_118hz_four_minute_reset_and_erased_becker_polaroid` | `diegetic_midnight_foghorn_reset_and_polaroid_swap` | At 00:00Z, SS Elysium's 118 Hz foghorn dims sconces 20%, freezes stewards, unlocks Deck Nine tide-doors, and swaps Kurt Becker's Zermatt-scarred Frame 14 for a scar-free duplicate. |
| 18 | 170 | `anom_174_public_twin_duel_leica_flash_breaks_unit_c01_poise` | `daylight_xenon_strobe_0_35s_optical_lock_before_witnesses` | A manual Leica xenon flash in broad Lido daylight freezes Unit C-01's (Marina's) left eyelid open for 0.35s before UN delegates, contrasting with Carmen's real collarbone coral scar. |
| 19 | 209 | `anom_213_marco_subdermal_spoof_ribbon_and_twelfth_clock_reel` | `human_infiltrator_subdermal_copper_transducer_and_1982_naval_dossier` | Marco is revealed to be a flesh-and-blood Italian naval officer (`Tenente di Vascello Marco Bellini`) who voluntarily underwent Veldman's March 1982 subdermal copper-ribbon disguise and acoustic memory shutter. |
| 20 | 271 | `anom_275_hofburg_lectern_one_236hz_flash_unmasks_unit_lon01` | `live_broadcast_sleeper_delegate_diagnostic_exposure` | A synchronized 236 Hz Channel Four injection + optical flash sparks Sir Nigel Ashworth's platinum UN rosette on live Eurovision, dumping `UNIT LON-ZERO-ONE. CONCORDIA REGISTRY CONFIRMED`. |

---

## 5. Long-Range Continuity Triumphs Verified Verbatim (Beat 1 -> Beat 320)

- **Beat 4 -> Beat 319 (315-beat financial callback):** Nadia Volkov jokes on the Brass Palm veranda in April 1985 that Carmen should have pocketed her `"forty thousand Swiss francs last July"` — exact to the franc from Nadia's Beat 4 library offer.
- **Beat 1 -> Beat 209 -> Beat 246 -> Beat 320 (320-beat object custody):** Marco's green sea-glass shard first appears in Beat 5/7, anchors his memory through Season 1's degauss coils, travels across Zermatt and SS Elysium, is revealed in Beat 209/210 as Henrik Veldman's tumbled borosilicate optical prism half of the 1974 Master Disarmament Key, caps Villa Calypso's volcanic horn at `00:18` in Beat 246, and rests beside Carmen's Leica in Vienna and Isla Paradiso through Beat 320.
- **Beat 123 -> Beat 125 -> Beat 140 -> Beat 199 -> Beat 209 -> Beat 317:** Marco's Matterhorn crampon wrist scar persists unreset across Seasons 2–5, providing physical foreshadowing of his human physiology confirmed in Beat 209.
- **Season 5 Transatlantic Clock Synchronization:** UTC vs. CET (+1h) vs. EST (-5h) clock offsets across Vienna, Isla Paradiso, and the 42-millisecond transatlantic copper-trunk zero-crossing (Beats 285–310) align cleanly to the minute.
