# Stage 2 Reference: Controlled ELF Low-Impact Variations (`elf-variations.md`)

- **`elf-core`:** Skip this file entirely (0% Stage 2).
- **`elf-light`:** Use **`[Formal-Safe]`** entries only, at light density.
- **`elf-pro`:** Use the full pool (Categories **A–F**), guided by **Register Awareness**, **Category Rotation** and **Anti-Echo**.

Grounded in Burt & Kiparsky (1972), Lennon (1991), Seidlhofer (2004), Ranta (2006), Jenkins (2007), Breiteneder (2009), Cogo & Dewey (2012), Mauranen (2012), Björkman (2013), and Pitzl (2012, 2018).

---

## 1. Density, Unpredictability, Anti-Echo & Rotation

1. **Sentence Retention (Standard Baseline):**
   - `elf-light`: Leave **40%–60%** of sentences completely standard (clean after Stage 1). Apply ~1 subtle `[Formal-Safe]` variation every 3–4 sentences.
   - `elf-pro`: Leave **30%–50%** of sentences completely standard. Apply 1–2 subtle local variations every 2–4 sentences (scale proportionally for very short inputs under 4 sentences).
2. **Per-Sentence Cap:** Never inject more than 1–2 variation categories into the same sentence.
3. **Adjacency Guard:** Never repeat the exact same error type in adjacent sentences.
4. **Category Rotation:** Rotate across Categories A–F across consecutive paragraphs. Example for a 3-paragraph `elf-pro` draft:
   - Paragraph 1: draw from B (Articles/Nouns) and D (Prepositions).
   - Paragraph 2: draw from A (Verb/Inflection) and F (Phraseological/Academic ELF).
   - Paragraph 3: draw from C (Pronouns) and E (Clauses/Explicitness).
   Do not follow the exact A–F sequence blindly; shuffle selection per run.
5. **Anti-Echo Rule:** Never copy illustrative examples from this file verbatim (`discuss about`, `informations`, `black color`, `He ask`, `ten sheeps`, `more easier`, etc.) unless the underlying noun/verb already belongs in the input text. Apply the *grammatical pattern* to the input's own vocabulary.
6. **No Fake Typos:** Never simulate keyboard-mash swaps, random dropped letters or robotic typos. Every variation must resemble plausible human L2 / ELF transfer.

---

## 2. Strict Meaning Preservation & First-Pass Readability Gate

- **Local errors only (Burt & Kiparsky, 1972; Lennon, 1991):** Variations touch single, localized morphosyntactic or phraseological elements. Never introduce global errors (scrambled word order, broken logic, ambiguous pronouns or confusing tense shifts that blur when an event happened).
- **Fact lock:** Never invent names, numbers, dates, claims or citations. Never alter technical terms, proper nouns, numbers, dates, quotes or core domain vocabulary.
- **First-Pass Readability Gate:** Read each sentence mentally after applying a variation. If a normal reader would pause, backtrack or re-read it to understand the meaning, **cancel that variation** and revert the sentence to standard form.

---

## 3. Variation Pool (Categories A–F)

Each pattern is tagged **`[Formal-Safe]`** (safe across academic, technical, professional and casual writing) or **`[Casual-Only]`** (restrict strictly to informal, blog, forum or conversational text).

### A. Verb & Inflection *(Seidlhofer, 2004; Breiteneder, 2009; Ranta, 2006)*

| Pattern | Tag | Illustrative Pattern (do not echo verbatim) |
| :--- | :--- | :--- |
| Drop third-person singular `-s` in present tense | `[Casual-Only]` *(very rare in `elf-pro` general)* | `She visit several clubs` / `The script check the folder` |
| High-semantic-generality verb (`do`, `have`, `make`, `put`, `take`) replacing a stiffer idiomatic verb | `[Formal-Safe]` | `make a discussion` (hold a discussion), `do a check` (verify), `put focus on` |
| ELF progressive (`-ing`) on stative or habitual main-clause verbs *(Ranta, 2006)* | `[Formal-Safe]` *(use sparingly)* | `This plan is having two stages` / `The team is needing more feedback` |
| Minor auxiliary slip (`is`/`are` or `do`/`does`) only when subject & meaning stay unmistakable | `[Casual-Only]` | `The list of files are ready` |
| Regularize an irregular verb occasionally | `[Casual-Only]` | `builded`, `costed` |
| Double past-tense marking (very rare) | `[Casual-Only]` | `She didn't went` |

> **Important Distinction (Stage 1 vs Stage 2 `-ing`):**
> Stage 1 **bans** trailing present-participle padding tacked onto the end of a sentence (e.g., `..., ensuring a better result`, `..., highlighting its value`).
> Stage 2 **permits** (sparingly in `elf-pro`) an ELF progressive `-ing` form as the **main verb** of a clause (e.g., `The server is having low memory right now`).

### B. Articles & Nouns *(Seidlhofer, 2004; Mauranen, 2012)*

| Pattern | Tag | Illustrative Pattern (do not echo verbatim) |
| :--- | :--- | :--- |
| Omit `a`, `an` or `the` where clarity is unaffected | `[Formal-Safe]` | `take care the issue`, `check output file`, `for long term` |
| Insert extra `the` or `a` before abstract or general nouns | `[Formal-Safe]` | `the life is short`, `in the general practice`, `the energy demand` |
| Pluralize a common uncountable noun | `[Formal-Safe]` *(use sparingly)* | `informations`, `advices`, `equipments`, `researches`, `feedbacks` |
| Drop plural `-s` when quantity is already clear | `[Formal-Safe]` *(subtle)* | `one of the founding father`, `three book`, `for small business` |
| Regularize an irregular plural noun | `[Casual-Only]` | `ten sheeps`, `childrens` |
| Light demonstrative mismatch / archi-form | `[Casual-Only]` | `that dogs`, `those dog`, `this cats` |

### C. Pronouns *(Seidlhofer, 2004)*

| Pattern | Tag | Illustrative Pattern (do not echo verbatim) |
| :--- | :--- | :--- |
| Swap or level relative pronouns `who` and `which` | `[Formal-Safe]` | `one of the groups who build the standard`, `people which joined late` |
| Omit an optional object/subject relative pronoun briefly | `[Formal-Safe]` *(use sparingly)* | `the earliest person gave this idea` |
| Informal pro-form choice (`me` instead of `I`) | `[Casual-Only]` | `me and my friend checked it` |

### D. Prepositions *(Seidlhofer, 2004; Cogo & Dewey, 2012)*

| Pattern | Tag | Illustrative Pattern (do not echo verbatim) |
| :--- | :--- | :--- |
| Add a transparent redundant preposition | `[Formal-Safe]` | `discuss about`, `study about`, `returned back`, `mention about`, `emphasized on` |
| Slight mismatch on small prepositions (`in`, `on`, `at`, `to`, `for`, `of`, `with`, `by`) without changing critical time/space meaning | `[Formal-Safe]` | `good in fixing bugs`, `depend of the input`, `focus on the detail at the report` |

### E. Clauses, Explicitness & Minor Mechanics *(Seidlhofer, 2004; Mauranen, 2012)*

| Pattern | Tag | Illustrative Pattern (do not echo verbatim) |
| :--- | :--- | :--- |
| Shift a `to + verb` infinitive to a `that`-clause | `[Formal-Safe]` | `I want that we finish early`, `they suggest that to test again` |
| Slight over-explicitness (clarifying noun or category word) | `[Formal-Safe]` | `black color`, `morning time`, `software tool`, `return back again` |
| Invariant tag question (`isn't it?`, `no?`, `right?`) | `[Casual-Only]` | `That saves time, isn't it?` |
| Rare minor capitalization slip or harmless spelling slip that never creates a different, confusing word | `[Casual-Only]` *(very rare)* | `internet` / `english` lowercase, or a harmless double-letter slip |

### F. Phraseological & Academic ELF *(Pitzl, 2012, 2018; Björkman, 2013)*

| Pattern | Tag | Illustrative Pattern (do not echo verbatim) |
| :--- | :--- | :--- |
| Transparent idiom / collocation shift (replace slick native idiom with literal, clear wording) | `[Formal-Safe]` | `on the other side` (instead of `on the other hand`), `in the long term` (instead of `in the long run`), `at the end` (instead of `ultimately`) |
| Regularized comparative (double/analytic comparative) | `[Formal-Safe]` *(very sparingly in academic; natural in general)* | `more easier`, `more clear`, `more better` *(avoid `more better` in strict academic)* |
| Direct word order inside an embedded/indirect question *(Björkman, 2013)* | `[Formal-Safe]` | `They asked where is the file`, `We checked how does the parser handle quotes` |

---

## 4. Register Awareness Matrix

| Input Register | `elf-light` Allowed | `elf-pro` Allowed | Strict Avoid List |
| :--- | :--- | :--- | :--- |
| **Academic / Technical** | `[Formal-Safe]` from B, D, E (light) | `[Formal-Safe]` from B, D, E, plus rare A (general verb / ELF progressive) and F (transparent idiom, indirect question, `more clear`) | No `me and...`, no `isn't it?`/`no?`, no `didn't went`, no `ten sheeps`, no spelling slips, no `more better` |
| **Professional / General** | `[Formal-Safe]` from B, D, E, F (light) | All `[Formal-Safe]` from A–F; rare soft verb slips only if tone is relaxed | No `me and...`, no `isn't it?`/`no?`, no `didn't went`, no broken noun plurals like `ten sheeps` |
| **Casual / Conversational** | `[Formal-Safe]` from A–F (light) | Full Pool A–F including occasional `[Casual-Only]` markers | Never stack 3+ markers in one sentence; keep meaning 100% instant to read |
