# StoryTree 4-Tier 6-Season Longform Pipeline (`~800k` Tokens / Series)

This pipeline constructs, validates, audits, and benchmarks **6-Season x 10-Episode = 60-Episode** prestige television screenplay series targeting **`~500,000` words (`~800,000` real tokens)** of pure Fountain screenplay per series (~45-48 hours of filmed runtime), with full timestamped protocol logging across every generation, audit, QA, and MMB-48 corruption step.

## The 4-Tier Context Hierarchy

To write 60 coherent hour-long episodes (~800k tokens) with true cross-season payoffs across 500k-750k tokens of separation while keeping the active writer context sharp (~80k-140k tokens) and free of raw Chain-of-Thought bloat, every series maintains four synchronized memory tiers:

| Tier | File(s) | Purpose & Budget |
|---|---|---|
| **Tier 0** | `tier0_master_bible.json` | Fixed Master Series Bible & 6-Season Arc Skeleton (~10k tok): world rules, exact multi-year Gregorian calendar & timezones, cast birth-years & arcs, S1-S6 macro turning points, and explicit **Long-Range Seeds** planted in S1-S2 that pay off in S4-S6. |
| **Tier 1** | `tier1_world_ledger.json` | Compact Living Canon & Epistemic Ledger (~20-30k tok): active `entities` (ages, locations, injuries, roles, loyalties), `epistemic_matrix` (who knows what, when learned, active false beliefs/fog-of-war), `object_custody` chains, `chronology_log`, and `open_promises` / `resolved_promises`. Compacted at every season boundary (`seal_season`). |
| **Tier 2** | `tier2_episode_extracts.jsonl`, `tier2_season_recaps.json` | Hierarchical Canon Memory (~35-45k tok across 60 eps): a verified 400-600 word factual extract for every completed episode (exact quotes, timestamps, numbers, causal transitions) plus a ~1,500-2,000 word Season Master Recap after every 10-episode season. |
| **Tier 3** | `s01/prose/s01_ep-01.fountain` .. `s06/prose/s06_ep-10.fountain` | Full Verbatim Fountain Screenplay (`~8,300-8,600` words/episode, 12-18 scenes/episode). Writer context includes **only the rolling last 2 episodes in full text** (~26k tok) PLUS **selective verbatim callback scenes** fetched on demand from earlier seasons when referenced by Tier 1 / Tier 0 seeds. |

## Strict 4-Stage Production & Benchmark Workflow

Every series progresses strictly in order, with every event logged to `protocol_log.jsonl` and `series_6season/FLEET_PROTOCOL_REPORT.md`:

1. **Stage 1 - Clean HQ 6-Season Series Generation (`S01E01` .. `S06E10`):**
   - Authored with Gemini 4 Neon agents via 5-episode season halves (`E01-E05`, `E06-E10`).
   - Hard ingest gate per episode: `>= 7,200` words (target `8,300-8,800`), `>= 8` Fountain `INT.`/`EXT.` sluglines, `0` em/en-dashes, `0` `\bPERMA\b`, `0` leakage/stubs, `0` mid-sentence cutoffs, `0` duplicate long paragraphs, strict age/rating firewall.
   - Season-boundary Gate-0 continuity pass & Tier-1 ledger compaction after every season (S1..S6).
2. **Stage 2 - Global Cross-Season Gate-0 Audit & Clean-Gold Seal:**
   - Multi-pass deterministic + semantic continuity, calendar/DST/leap-year, physics, epistemic fog-of-war, and character-age audit across all 60 episodes (`~500k` words).
   - Seals immutable `benchmarks/<series_id>/clean_gold/` (`CLEAN_GOLD_VERIFIED`, SHA-256).
3. **Stage 3 - Track-A Uniform `8x12 = 96` Clean-Gold QA Catalog:**
   - Strictly validated (`strict_core_quotas=True`, `0` errors / `0` warnings, 100% verbatim evidence spans), emphasizing long-distance cross-season arcs (`S01` <-> `S06`).
4. **Stage 4 - Track-B `3x48 = 144` Subtle MMB-48 Corrupted Fork + `20` Negative Controls:**
   - Exact `3` subtle, natural screenplay corruptions per class `F01..F48` distributed across all 6 seasons (`~24` per season) with high cross-season premise distance, `0` premise collisions, `0` leakage, `0` errors/warnings.

## Flagship 5-Series Roster

| Series ID | Style Inspiration | Rating Firewall | Setting & Core Premise |
|---|---|---|---|
| `s6_01_villa_solstice_84` | Hotel Paradiso Style | 18+ HBO Prestige (22+ consenting adults) | 1984-1989 Mediterranean/Caribbean Cold War spy-resort noir, synthetic body-doubles, Polaroid surveillance wall, covert summits. |
| `s6_02_crown_of_salt_and_ash` | Game of Thrones Style | 18+ HBO Prestige (22+ consenting adults) | Multi-POV feudal-political & low-occult dynasty epic across seven maritime/mountain houses, disputed succession, winter blockade, ancient blood-charters. |
| `s6_03_second_skin_protocol` | Humans Style | Clean TV-14 / PG-13 | Grounded near-future British/European domestic & institutional sci-fi drama on conscious household synths, family loyalties, and firmware personhood. |
| `s6_04_pinehollow_almanac` | Gravity Falls Style | Strict Clean PG (Ages 8-12) | Sibling summer-mystery comedy-adventure in a quirky Pacific Northwest timber town with coded journals, eccentric great-uncle, and friendly clockwork folklore across 6 arcs. |
| `s6_05_four_tides_chronicle` | Avatar: The Last Airbender Style | Clean PG-13 / TV-14 | Four-nation elemental-craft journey epic following a young balance-keeper and found-family crew mastering four disciplines across 6 storybooks to end a century-long industrial war. |
