# Prose & Screenplay Constraints (Anti-Slop, HBO Dialogue Discipline & Consistency)

> Derived from `LAION-AI/storytree` (`docs/10-prose-system-prompt.md`, `docs/09-anthropic-prose-research.md`) and adapted for **HBO-style prestige TV screenplays (default)** and **long-form novel series**.
>
> **Important**: Prompts alone do not stop slop or drift. Every written scene MUST be scanned by `python3 -m engine slop-scan` and verified against its `scenes.json` beat contract.

---

## 1. Universal Anti-Slop Ban List (Both Screenplays & Novels)

### Banned Involuntary Somatic Tells
Emotion is carried by what a character **does, chooses, says, or withholds** — NEVER by automated body clichés. **Banned outright** (including morphological variants):
- `mouth went dry` / `mouth was dry`
- `throat tightened` / `lump in her/his throat`
- `jaw tightened` / `jaw clenched`
- `stomach dropped` / `knot in her/his stomach`
- `blood ran cold` / `blood went cold`
- `heart hammered` / `heart pounded` / `pulse quickened`
- `breath caught` / `let out a breath she didn't know she was holding`
- `chest tightened`
- `fingers tightened around` / `knuckles turned white` / `knuckles white`
- `eyes flicked` / `gaze flicked` / `eyes snapped open` / `squeezed her/his eyes shut`
- `shiver(s) down/up` + `spine` / `skin crawled`
- `felt a mix of`

### Banned Filler Phrases & AI Clichés
- `couldn't help but`, `despite herself/himself`
- `eyes sparkled / gleamed / glinted / twinkled / glowed`
- `half-lidded`, `husky`, `ministrations`, `dimly lit`, `ethereal`
- `kaleidoscope`, `cacophony`, `a testament to`, `tapestry`, `symphony`
- `delve`, `realm`, `myriad`, `echoed in the silence`
- `the air was filled with`, `the air was thick with`, `tension hung thick`
- `like a physical blow`, `took a step toward`

### Banned Dialogue Tags & Speech Verbs (Novel Prose & Screenplay Parentheticals)
- In novel prose: stick to `said` and `asked`. **NEVER** append voice modifiers (`said, voice low / flat / rough / tight / trembling`, `barely above a whisper`, `voice thick with`), and never repeat the same tag template twice in one scene.
- In screenplays: keep parentheticals ultra-rare (≤2 per scene) and strictly functional (e.g., `(on phone)`, `(to Mara)`, `(beat)` — NEVER adverbial emotion instructions like `(angrily)`, `(voice trembling)`).
- Banned speech verbs: `rasped`, `hissed`, `purred`, `growled`, `breathed`, `wheezed`, `droned`, `stammered`, `shrieked`, `chuckled darkly`, `mused`, `intoned`.

### Banned Rhetorical Structures
1. **`"Not just X, but Y"` and every variant (`"It wasn't X. It was Y."`)** — the #1 LLM slop marker. Eliminate completely.
2. **Tricolons for emphasis** (three parallel clauses/nouns stacked for cadence).
3. **Portentous one-line closing fragments** at scene ends (*"And nothing would ever be the same."*, *"War had begun."*).
4. **Em-dash overuse**: max **2 em dashes per 1,000 words** (outside legitimate interrupted screenplay dialogue using `--`).
5. **Stating the theme or moral**: zero aphorisms, zero `"the truth is..."`, zero sentence explaining what the scene meant. If deleting a sentence loses only the moral, delete it.

### Restraint-Tic Cap (Anti-Overcorrection Rule)
Measured in `storytree` (`docs/09` §C.2): banning somatic tells causes models to swap them for **silence/staring/hand tics**. Therefore, **per scene, use AT MOST ONE of the following** (and vary which one across consecutive scenes):
1. A character saying nothing / `"Nobody said anything"` / `(silence)`
2. A character looking/staring at something `"for a long time"` / `"a beat too long"`
3. A described hand placement (`"puts her hand flat on the table"`)
4. An explicit clock time stated in narration/action

---

## 2. Medium Profile A — HBO Prestige TV Screenplay *(DEFAULT)*

Think *Succession*, *The Wire*, *The Sopranos*, *Deadwood*, *Chernobyl*, *Better Call Saul*.

### Format (Fountain)
- Standard sluglines: `INT. HARBOR ARCHIVE - NIGHT` or `EXT. MARROWBRIDGE PIER - DAWN`
- Character cues in ALL CAPS (`MIRA`), dialogue directly underneath, lean present-tense action lines.
- Episode headers in assembled output use neutral benchmark-safe format:
  `=== EPISODE 01 ===` / `[SCENE S001]` (never embed plot IDs, F-IDs, or gold notes!).

### The HBO Dialogue & Action Discipline
1. **Dialogue-Dominant (65%–75% of scene words).** People talk, interrupt, deflect, negotiate, lie, joke, misdirect, and talk past each other. Minimize stage-direction "blabla."
2. **Lean Camera-and-Microphone Action Lines.** Max 1–3 lines per action block. Write ONLY what can be seen or heard. **ZERO unfilmable interior narration** (*"She realizes he is lying and remembers her father's betrayal"* is strictly forbidden — show the concrete act or spoken deflection instead!).
3. **Subtext Through Oblique Answers.** Characters rarely answer the literal question asked. They answer the threat underneath it, pivot to a grievance, or weaponize a seemingly mundane fact.
4. **Overlaps, Interruptions & Distinct Cadences.** Honor each character's `speech_signature` (`sentence_shape`, `vocabulary_domain`, `verbal_tic`, `never_says`, `under_stress`). Use `--` for mid-word interruptions when power collides.
5. **No Speechifying.** Except when a scene explicitly stages a formal testimony/pitch, keep individual dialogue turns tight (1–5 lines); break longer turns with resistance, interruption, or physical business.
6. **Naturalistic Implicit Planting.** For Long-Context QA benchmarks, weave `implicit_facts_planted` seamlessly into offhand remarks, workplace jargon, or secondary arguments — NEVER spotlight them with dramatic pauses or narrator italics.

---

## 3. Medium Profile B — Long-Form Novel Series *(OPTIONAL)*

1. **Establish who, where, and the live problem within the first 120 words.**
2. **Sensory, load-bearing imagery**: name the exact object, material, temperature, or measurement. One fresh concrete image per scene beats three decorative ones.
3. **Honor `focalization` strictly (MMB-48 F43!)**: In `third_limited` or `first_person`, the narration may NEVER report another character's private thoughts or offstage world facts outside the focal character's `mind` ledger.
4. **Vary across scenes**: Do not reuse the previous scene's opening move, closing move, or psychic distance. Vary chapter rhythms across full scenes, half-scenes, and compressed transitions.

---

## 4. Scene-Level Structural & Consistency Checklist (Before Returning Prose)

- [ ] Every beat's required action, dialogue intent, and state transition is visibly/audibly realized.
- [ ] Every `implicit_facts_planted` item is organically present in the scene without lecturing.
- [ ] **Zero W → M omniscience leaks**: No character uses an unintroduced name (F01), undisclosed alias (F02), unwitnessed offstage fact (F07/F08/F13), unread delayed message (F29), unlearned codeword (F31), dream event (F46), or author note (F47).
- [ ] **Valid character misunderstandings are PRESERVED**: If `M[actor]` holds a false belief, write the character acting naturally on that false belief — do NOT "helpfully" correct them!
- [ ] Counts, ages, dates, elapsed time, and clock times are arithmetically consistent (recomputed, not estimated).
- [ ] Every unique object has at most one physical custodian at a time.
- [ ] At least one failure, refusal, or counter-force occurs before any turn resolves; resolutions cost something nameable.
- [ ] `python3 -m engine slop-scan` passes cleanly.
