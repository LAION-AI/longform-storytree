# Skill 07 — Prose Realization: HBO Prestige TV Screenplay (Default) & Novel Series (`L7`)

**When to load**: Stage 7 only — AFTER `scenes.json` passes `python3 -m engine validate` with **0 errors**.
**Companion reference**: `reference/prose_constraints.md` and `reference/anti_cliche_naming_and_tropes.md` (MANDATORY!).
**Outputs**:
- `screenplay_hbo` (default): `<series_dir>/sNN/prose/ep-XX_sc-YYY.fountain`
- `novel_series` (optional): `<series_dir>/sNN/prose/ep-XX_sc-YYY.md`

---

## 1. The Cardinal Rule of Stage 7

**You are realizing a locked semantic contract — NOT inventing new canonical plot facts.**
- Every required event, beat transition, state change, `implicit_facts_planted` clue, and `someone_behaves_badly` beat MUST land visibly/audibly on the page.
- Every character's epistemic boundary (`mind` state from `fold.py` at scene entry) is SACRED:
  - If Mira believes the ledger is in the blue crate (`false_belief`), she acts with genuine confidence toward the blue crate.
  - If Lena only knows `"Mr. Gray"` (`knows_real_identity: false`), she NEVER calls him `"Felix"` — even if the omniscient reader or another character knows.
  - If Rowan's letter hasn't been read yet (`read_at > scene_time`), he acts strictly on yesterday's info.
- **Parallelization**: Because `scenes.json` already has fold-verified `entry_states` and `exit_states`, all scenes in an episode (or across episodes) can be written **in parallel** once Stage 6 passes validation! Only feed each prose worker:
  1. That scene's full object from `scenes.json` (beats, `minds_delta`, `specimen_exchange`, `implicit_facts_planted`, `continuity_facts`).
  2. The `speech_signature` and `mind` entry snapshot for every character in `scene.present`.
  3. The last 10 lines of the immediately preceding scene (for rhythm/contrast — never repeat the same opening move!).
  4. `reference/prose_constraints.md`.

---

## 2. Default Profile: HBO Prestige TV Screenplay (`.fountain`)

### Target Texture
- **65%–75% character dialogue**; **25%–35% razor-lean action/sluglines**.
- Think *Succession*, *The Wire*, *Better Call Saul*, *Chernobyl*: smart, flawed, self-interested professionals talking past each other, weaponizing facts, interrupting, concealing agendas behind competence and workplace jargon.
- **Zero "blabla"**: NO novelistic weather paragraphs, NO poetic atmosphere dumps, NO unfilmable inner-thought descriptions (*"Mira thinks about her father"* → CUT!). Everything on the page must be photographable by a camera or recordable by a boom mic.

### Formatting Rules (Clean Fountain)
```fountain
INT. MARROWBRIDGE ARCHIVE - MORNING

Fluorescent tube buzzes over oak tables. MIRA VALE (39) logs a thick ledger, lowers it into a blue crate. Shifts weight off her left knee.

MIRA
March fourteenth, Ada. Not sixteenth. Sign the pink copy.

ADA BELL (58) holds a freight slip to the light. Doesn't pick up the pen.

ADA
Harbor seal's smudged on line four. Sol's clerks eat smudges for breakfast.

MIRA
You know what Sol eats for breakfast? Unlogged originals sitting in open crates.

ADA
Then send Kian down to fetch the second key. Unless you're taking the stairs again.

Mira stops. Sets the pen squarely beside the pink slip.

MIRA
Kian's at the bridge. Sign it, Ada.
```

Look at what those 18 lines accomplish:
- Dialogue carries 75%+ of the load, zero stage-direction bloat.
- Distinct voices (Mira: dates, short clipped imperatives; Ada: wry deflection, institutional idioms).
- Plants `imp-001` (Mira's left knee / stairs / elevator avoidance) naturally inside Ada's barbed dig — NEVER lectured!
- Zero banned somatic tells, zero "not just X, but Y", zero parenthetical adverbs.

### Episode Transitions & Cliffhangers
- **Cold Open / Episode Opening**: Raise a live question within the first 120 words. If picking up a `cliffhanger_bridge` from the prior episode, match exact physical continuity (`continuity_facts`: lighting, clothing, object custody, exact stance!).
- **Episode Ending**: Land the declared `cliffhanger_or_button` sharply and **CUT TO BLACK** (or hard end on the exact turning line/image) — zero portentous narrator fragments.

---

## 3. Optional Profile: Long-Form Novel Series (`.md`)

Use when `series_root.medium == "novel_series"`:
- Respect `scene.focalization` strictly (MMB-48 `F43`): in `third_limited`, NEVER step into another character's head or mention offstage truths the focal character cannot know.
- Keep dialogue ratio ~35%–55%; anchor emotion in concrete physical/sensory particulars (Frey Vol. II Empathy rung), NOT banned somatic clichés.
- Vary opening move, closing move, and psychic distance across consecutive scenes.
- Keep chapter/part boundaries aligned with `episode_id` (here `bk-01` / `ch-01`).

---

## 4. Mandatory Post-Scene Verification Loop

After writing each scene (or batch of scenes), run:
```bash
# 1. Mechanical anti-slop + restraint-tic + dialogue-ratio + word-budget scan
python3 -m engine slop-scan --series <series_dir> --season s01

# 2. Whole-graph + prose completeness validation
python3 -m engine validate --series <series_dir> --season s01
```
Then run a **cross-model semantic & epistemic check** on a stratified sample (and every cliffhanger/ToM-critical scene):
1. Did every beat's required event and `implicit_facts_planted` appear cleanly?
2. Did ANY character use information absent from their `mind` entry state? (If yes → rewrite immediately; NEVER poison the clean master!)
3. Cover character names on a 10-line exchange — can you still tell who is speaking?
4. Do counts, clock times, and object custody match `scenes.json` arithmetically?
