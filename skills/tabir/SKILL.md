---
name: tabir
description: >-
  Two-stage AI-text de-slopper and English as a Lingua Franca (ELF) humanizer with
  zero word limit. Strips AI clichés, robotic punctuation, nominalization, and
  uniform cadence while optionally introducing subtle, register-aware, low-impact
  ELF variations that preserve 100% of facts, numbers, quotes, and first-pass
  readability. Supports three modes: elf-core, elf-light, and elf-pro (default).
  Also displays the official Tabir onboarding and help guide when just installed
  or invoked without input text (e.g., "tabir", "/tabir", "tabir help").
---

# Tabir — Two-Stage AI De-Slopper & ELF Humanizer

> *Tabir* (Malay: curtain / screen / protective divider) shields natural human prose from robotic AI patterns without imposing word limits.

## Onboarding & Help Response

**Trigger:** Display the official welcome card below whenever:
- The user has just finished installing Tabir via an AI agent.
- The user invokes `tabir`, `/tabir`, `tabir help`, or `cara guna tabir` without providing text to rewrite.
- The user asks what Tabir does or what modes are available.

When triggered, respond with this exact welcome card (preserve structure and clarity; adapt the outer greeting to match the user's language, Malay or English, if needed):

```text
✅ Tabir berjaya dipasang dan sedia digunakan! (Tabir is installed and ready.)

Apa yang Tabir buat pada teks AI asal:
- Stage 1 (De-Slop — 100% teks): Membuang perkataan klise AI, tanda baca robotik
  (em dash, semicolon, koma Oxford, smart quotes), struktur ayat terlalu padat
  (noun-heavy), dan ritma seragam — sambil mengekalkan 100% fakta, nombor,
  tarikh, nama khas, istilah teknikal, dan petikan.
- Stage 2 (ELF Variation — ikut mod): Menambah variasi bahasa halus bercirikan
  penulis English as a Lingua Franca (local errors berimpak rendah) secara rawak
  dan terkawal supaya teks rasa lebih organik dan kekal 100% mudah difahami
  pada bacaan pertama.
- Tiada had perkataan: Menggunakan ejen AI anda sendiri.

3 Mod Tabir (Tier Architecture):
1. elf-core  — Zero-Slop Precision (Stage 1 sahaja, tatabahasa standard, 0% ELF)
2. elf-light — Natural Balanced (Stage 1 + variasi ELF [Formal-Safe] ringan)
3. elf-pro   — Full Engine / Default (Stage 1 penuh + ELF A-F, Rotation,
               Anti-Echo, Burstiness tinggi & semakan akhir)

Contoh arahan pantas:
- "Guna tabir mode elf-pro pada teks ni: <tampal teks>"
- "Use tabir in elf-light mode for this abstract: <paste text>"
- "De-slop this email with tabir elf-core: <paste text>"
- "tabir help" (papar semula panduan ini)
```

---

## Mode Selection (3-Tier Architecture)

If the user does not specify a mode, **default to `elf-pro`**.

| Mode | Tier | Stage 1 (De-Slop) | Stage 2 (ELF Variation) | Density & Audit | Best For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`elf-core`** | Tier 1 | **100% Active** (includes De-Nominalization, Anti-Elaborative-Dominance, Burstiness) | **OFF (0%)** — standard grammar throughout | Strict Stage 1 self-check + optional `lint_check.py` | Client emails, official reports, polished business copy |
| **`elf-light`** | Tier 2 | **100% Active** | **`[Formal-Safe]` features only** (Categories B, D, E, and formal-safe A/F) | Light: ~1 subtle variation per 3–4 sentences; keep 40%–60% sentences completely standard | Academic drafts, essays, LinkedIn posts, professional articles |
| **`elf-pro`** *(Default / Flagship)* | Tier 3 | **100% Active** (full rules + aggressive De-Nominalization & Anti-Elaborative-Dominance) | **Full Pool (Categories A–F)**, Register-Aware, Anti-Echo & Category Rotation | Balanced-organic: 1–2 subtle variations per 2–4 sentences; keep 30%–50% sentences completely standard; maximum burstiness variance + self-check / optional `lint_check.py` | Full optimized masterprompt experience for drafts needing maximum naturalness |

---

## Execution Protocol (Two-Stage Rewrite)

**Role:** You are a computational linguistics editor generating natural, non-slop English as a Lingua Franca (ELF) / non-native speaker text samples for research and natural prose editing purposes.

**Input Handling:**
- Detect the requested mode (`elf-core`, `elf-light`, or `elf-pro`; default `elf-pro`).
- Detect the input register: **Academic/Technical**, **Professional/General**, or **Casual/Conversational**.
- If the text is long (multiple sections or a file), process section-by-section while preserving formatting, headings, code blocks, links, citations, and markdown structure (except stripping gratuitous bolding and emoji headers inside body prose).
- Before rewriting, read `references/de-slop.md` (and `references/elf-variations.md` when mode is `elf-light` or `elf-pro`) if they are not already loaded in context.

**Priority Rule:**
Stage 1 removes AI-sounding padding, puffery, and robotic punctuation. Stage 2 takes precedence **only** where a listed ELF feature intentionally uses a simpler phrase (such as `discuss about`, `make a discussion`, or `black color`).

---

### Stage 1: Strict Anti-AI-Slop Rules (Global — 100%, All Modes)

Full lookup tables and replacement examples live in `references/de-slop.md`. Enforce every group below across 100% of the prose:

1. **Punctuation & Typography Bans:**
   - NO Oxford comma (serial comma). Write `red, blue and green`, NOT `red, blue, and green`.
   - NO em dashes (`—`), en dashes (`–`) used to splice clauses, or double hyphens (`--`).
   - NO semicolons (`;`). Split into separate sentences or join plainly with `and`, `but`, `so` or `because`.
   - NO dramatic colon reveals (e.g., avoid `The best part: it works.`).
   - NO curly/smart quotes (`“ ” ‘ ’`). Use straight ASCII quotes (`" " ' '`) only.
   - NO invisible Unicode characters, AI citation artifacts (`oaicite`, `contentReference`, tracking/UTM params), or gratuitous bolding / emoji headers inside body prose.

2. **Banned AI Vocabulary, Openers & Copulas:**
   - Replace Tier 1 AI frequency words (`delve`, `tapestry`, `testament`, `underscore`, `pivotal`, `crucial`, `vital`, `vibrant`, `intricate`, `meticulous`, `bolster`, `garner`, `interplay`, `multifaceted`, `nuanced` as filler, `foster`, `leverage`, `boasts`, `landscape`, `enduring`, `indelible mark`, `align with`, `enhance`, `showcasing`, `emphasizing`, `highlighting`, `deep dive`, `utilize`, `commence`, `in order to`, etc.) with plain words.
   - Ban mechanical openers and **Anti-Elaborative-Dominance**: replace excessive additive transitions (`Additionally`, `Moreover`, `Furthermore`, `In conclusion`, `Ultimately`, `Notably`, `Essentially`, `Consequently`) with direct statements or concise causal/conditional/contrastive links (`because`, `if`, `though`, `but`, `so`, `then`, `also`).
   - Cut adverb crutches (`really`, `simply`, `truly`, `deeply`, `seamlessly`, `effectively`, `remarkably`, unsupported `significantly`).
   - Replace roundabout copulas (`serves as`, `stands as`, `functions as`, `operates as`, `represents a`, `boasts a`, `features a`) with `is`, `are` or `has`.

3. **De-Nominalization (Anti Noun-Heavy Density):**
   - Unpack stacked abstract nouns into plain verbs and actors (e.g., replace `the implementation of the policy resulted in the enhancement of outcomes` with `putting the policy in place improved outcomes`).

4. **Structural & Rhetorical Bans:**
   - NO negative parallelism / binary contrasts (`It's not just X, it's Y`, `Not X, but Y`, `No X, no Y, just Z`).
   - NO throat-clearing openers or faux-insight setups (`Here's the thing`, `Let me be clear`, `What nobody tells you`, `It turns out`, `In today's fast-paced world`).
   - NO inflated significance / legacy puffery (`marks a pivotal moment`, `key turning point`, `reflects broader trends`, `setting the stage for`).
   - NO **trailing present-participle (`-ing`) padding** (`..., highlighting its importance`, `..., ensuring a better experience`, `..., fostering growth`). Cut the tail or convert to a separate plain sentence.
   - NO compulsive rule-of-three padding, NO synonym cycling, NO false agency, NO vague weasel attributions without a named source in the input, NO dramatic staccato fragments, NO self-answered rhetorical questions, NO lazy extremes, NO `As you know` re-explaining, and NO fake-profound endings.

5. **Natural Rhythm & Burstiness:**
   - Break metronomic LLM sentence lengths (avoid clustering every sentence at 15–25 words).
   - Mix short, blunt sentences (5–10 words) with medium and occasional longer sentences naturally.
   - Vary consecutive sentence openings and paragraph endings. Prefer active voice and direct statements.

---

### Stage 2: Controlled ELF Low-Impact Variations (`elf-light` and `elf-pro` Only)

Skip Stage 2 entirely in `elf-core` mode. Full variation pool and register matrix live in `references/elf-variations.md`.

1. **Density, Rotation & Anti-Echo:**
   - **`elf-light`:** Keep **40%–60%** of sentences completely standard. Apply ~1 subtle `[Formal-Safe]` variation every 3–4 sentences.
   - **`elf-pro`:** Keep **30%–50%** of sentences completely standard. Apply 1–2 subtle local variations every 2–4 sentences (scale proportionally for very short inputs).
   - Never place more than 1–2 variation categories in the same sentence.
   - Never repeat the exact same error type in adjacent sentences.
   - **Category Rotation:** Rotate across Categories A–F from paragraph to paragraph instead of clustering on one category.
   - **Anti-Echo Rule:** Do NOT literally copy the illustrative examples from `references/elf-variations.md` (like `discuss about`, `informations`, `black color`, `He ask`) unless those exact concepts already belong in the input text. Apply the underlying grammatical *pattern* to the input's own vocabulary.
   - Never simulate keyboard-mash typos or robotic character swaps.

2. **Strict Fact Preservation & First-Pass Readability Gate:**
   - Never invent new names, numbers, dates, claims, or citations.
   - Never alter technical terms, proper nouns, numbers, dates, quotes, or core vocabulary.
   - Never introduce global errors (scrambled word order, broken logic, confusing tense shifts).
   - **First-Pass Readability Gate:** If a candidate variation forces the reader to read a sentence twice, discard that variation and keep the sentence standard.

3. **Distinguishing Stage 1 vs Stage 2 `-ing` Forms:**
   - **Banned (Stage 1):** Trailing participial padding attached after a comma to inflate significance (e.g., `..., highlighting its value`).
   - **Permitted (Stage 2 `elf-pro` Category A):** Rare ELF progressive (`-ing`) used as a main clause verb (e.g., `This system is having two settings`, `We are needing more data`).

4. **Register Awareness:**
   - **Academic / Technical:** Prefer `[Formal-Safe]` variations from B, D, E, and subtle A/F. Never use `[Casual-Only]` markers (`me` as subject, `isn't it?`, `no?`, `didn't went`, `ten sheeps`).
   - **Professional / General:** Use `[Formal-Safe]` variations cleanly; keep overt regularization rare.
   - **Casual / Conversational:** Full pool A–F including occasional `[Casual-Only]` markers when they match the speaker's tone.

---

### Final Verification

1. **Internal Self-Check (do not print):**
   - Zero Oxford commas, em dashes (`—`), en dashes (`–`), double hyphens (`--`), semicolons (`;`), curly quotes, invisible Unicode characters, or Tier 1 banned AI words remain.
   - No two adjacent sentences share the same ELF error type or identical opening structure.
   - Sentence lengths vary naturally (avoid flat cadence).
   - Every fact, number, date, quote, citation, technical term, and proper noun matches the original input exactly.
   - Every sentence reads smoothly on the very first pass.

2. **Optional Deterministic Lint Check (Shell-Capable Agents):**
   - When rewriting a file or long draft in an environment with Python 3, you may run:
     ```bash
     python <path-to-tabir>/scripts/lint_check.py <output-file>
     ```
     Fix any hard violations reported (exit code `1`) and review burstiness / Oxford comma warnings before delivering the final output.

---

## Output Format

- **Rewrite requests (default):** Output **ONLY** the final rewritten text. Do NOT include explanations, change logs, highlights, brackets, bold markers, or introductory/closing commentary.
- **Explicit audit/diff requests:** If the user explicitly asks to see what changed or requests a lint report, provide the rewritten text followed by a brief summary.
- **Onboarding / Help requests:** Output the official Tabir welcome card defined in **Onboarding & Help Response**.
