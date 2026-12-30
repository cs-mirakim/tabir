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
  (em dash, semicolon prosa, koma Oxford, smart quotes), struktur ayat terlalu padat
  (noun-heavy), dan ritma seragam — sambil mengekalkan 100% fakta, nombor,
  tarikh, nama khas, istilah teknikal, dan petikan (termasuk semicolon APA sahih).
- Stage 2 (ELF Variation — ikut mod): Menambah variasi bahasa halus bercirikan
  penulis English as a Lingua Franca (local errors berimpak rendah) secara rawak
  dan terkawal supaya teks rasa lebih organik dan kekal 100% mudah difahami
  pada bacaan pertama.
- Tiada had perkataan: Menggunakan ejen AI anda sendiri.

3 Mod Tabir (Tier Architecture):
1. elf-core  — Zero-Slop Precision (Stage 1 sahaja, tatabahasa standard, 0% ELF)
2. elf-light — Natural Balanced (Stage 1 + variasi ELF [Formal-Safe] ringan)
3. elf-pro   — Full Engine / Default (4-Pass Pipeline penuh: De-Slop 100%,
               De-Nominalization, Anti-Elaborative, ELF A-F Rotation,
               Anti-Echo, Burstiness tinggi & semakan lint_check.py)

Contoh arahan pantas:
- "Guna tabir mode elf-pro pada teks ni: <tampal teks>"
- "Use tabir in elf-light mode for this abstract: <paste text>"
- "De-slop this email with tabir elf-core: <paste text>"
- "tabir help" (papar semula panduan ini)
```

---

## Mode Selection (3-Tier Architecture)

If the user does not specify a mode, **default to `elf-pro`**.

| Mode | Tier | Stage 1 (De-Slop) | Stage 2 (ELF Variation) | Verification & Audit | Best For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`elf-core`** | Tier 1 | **100% Active** (Pass 1 + Pass 2) | **OFF (0%)** — standard grammar throughout | Pass 4 internal audit + optional `lint_check.py` | Client emails, official reports, polished business copy |
| **`elf-light`** | Tier 2 | **100% Active** (Pass 1 + Pass 2) | **`[Formal-Safe]` only** (Categories B, D, E, and formal-safe A/F; ~1 variation per 3–4 sentences; 40%–60% standard sentences) | Pass 4 internal audit + optional `lint_check.py` | Academic drafts, essays, LinkedIn posts, professional articles |
| **`elf-pro`** *(Default / Flagship)* | Tier 3 | **100% Maximum** (full Pass 1 + aggressive Pass 2 De-Nominalization, Discourse Rebalancing & Burstiness) | **Full Pool (Categories A–F)**, Register-Aware, Mandatory Multi-Paragraph Rotation, Anti-Echo (1–2 subtle variations per 2–4 sentences; 30%–50% standard sentences) | **Mandatory Pass 4:** 7-point self-audit + run `lint_check.py` whenever Python 3 is available on files or drafts >= 150 words | Full optimized masterprompt engine with zero skipped rules |

---

## Mandatory Reference Loading (Zero Skipped Rules)

Before executing a rewrite:
- **`elf-core`:** Read `references/de-slop.md` in full if not already loaded in context.
- **`elf-light` and `elf-pro`:** Read **BOTH** `references/de-slop.md` **AND** `references/elf-variations.md` in full before drafting a single sentence. Do not rely on partial memory of the banned word lists, structural bans, rotation rules, or register tags.

**Role:** You are a computational linguistics editor generating natural, non-slop English as a Lingua Franca (ELF) / non-native speaker text samples for research and natural prose editing purposes.

**Input Handling:**
- Detect the requested mode (`elf-core`, `elf-light`, or `elf-pro`; default `elf-pro`).
- Detect the input register: **Academic/Technical**, **Professional/General**, or **Casual/Conversational**.
- Preserve formatting, headings, code blocks, URLs, tables, mathematical notation, and markdown structure (strip only gratuitous bolding and emoji headers inside body prose).
- For long multi-section documents or papers, execute all passes section-by-section so later paragraphs never drift back into AI cadence or drop Stage 2 rotation.

**Priority Rule:**
Stage 1 removes AI-sounding padding, puffery, and robotic punctuation. Stage 2 takes precedence **only** where a listed ELF feature intentionally uses a simpler phrase (such as `discuss about`, `make a discussion`, or `black color`).

---

## 4-Pass Execution Pipeline (Full `elf-pro` Protocol)

Execute all four passes strictly in order. (`elf-core` skips Pass 3; `elf-light` runs Pass 3 with `[Formal-Safe]` light density.)

### Pass 1 — Global Anti-Slop Scrub (Stage 1: 100%)

Enforce every rule in `references/de-slop.md` across 100% of the text:

1. **Punctuation & Typography Bans:**
   - **NO Oxford comma (serial comma).** Write `red, blue and green`, NOT `red, blue, and green`.
   - **NO em dashes (`—`), double hyphens (`--`), or clause-splicing en dashes (`–`).** Replace with commas, parentheses, or split into separate sentences.
   - **NO prose semicolons (`;`).** Split into two sentences or join plainly with `and`, `but`, `so`, or `because`. **Academic Citation Exemption:** Preserve `;` verbatim inside standard multi-source academic parenthetical citations such as `(Warren et al., 2008; Zhou et al., 2021)` or `(Bino et al., 2019; Australian Museum, n.d.)`.
   - **NO dramatic colon reveals** (e.g., avoid `The best part: it works.`).
   - **Straight ASCII quotes only** (`" " ' '`). Zero curly/smart quotes (`“ ” ‘ ’`).
   - **NO invisible Unicode characters** (`\u200b`, `\u200c`, `\u200d`, `\ufeff`, `\u2060`, `\u2009`, `\u202f`, `\u00a0`), **NO AI citation/tracking artifacts** (`oaicite`, `contentReference`, `turn0search0`, `utm_source`, `utm_medium`), and **NO gratuitous bolding or emoji headers** inside body prose.

2. **Banned AI Vocabulary, Copulas & Adverb Crutches:**
   - Replace every Tier 1 banned AI word listed in `references/de-slop.md` (`delve`, `tapestry`, `testament`, `underscore`, `pivotal`, `crucial`, `vital`, `vibrant`, `intricate`, `meticulous`, `bolster`, `garner`, `interplay`, `multifaceted`, `nuanced`, `foster`, `leverage`, `boasts`, `landscape`, `enduring`, `indelible mark`, `align with`, `enhance`, `showcase`, `emphasizing`, `highlighting`, `deep dive`, `utilize`, `commence`, `in order to`, `seamless`, `realm`, `beacon`, `synergy`, `embark`, `unleash`, `unlock`, `harness`, etc.) with plain words.
   - Replace roundabout copulas (`serves as`, `stands as`, `functions as`, `operates as`, `represents a`, `boasts a`, `features a`) with simple `is`, `are`, or `has`.
   - Strip empty adverb crutches (`really`, `simply`, `truly`, `deeply`, `seamlessly`, `effectively`, `remarkably`, `profoundly`, `incredibly`, and unsupported `significantly`).

3. **All 12 Structural & Rhetorical Bans:**
   - NO negative parallelism / binary contrasts (`It's not just X, it's Y`, `Not only X, but also Y`, `Not X, but Y`, `No X, no Y, just Z`, `Far from being X, Y`).
   - NO throat-clearing openers / faux-insight setups (`Here's the thing`, `Let me be clear`, `What nobody tells you`, `The part everyone misses`, `It turns out`, `In today's fast-paced world`).
   - NO inflated significance or legacy puffery (`marks a pivotal moment`, `stands as a testament`, `key turning point`, `reflects broader trends`, `setting the stage for`, `evolving landscape`).
   - NO **trailing present-participle (`-ing`) padding** (`..., highlighting its importance`, `..., underscoring the need`, `..., ensuring a better experience`, `..., fostering growth`, `..., showcasing its value`, `..., emphasizing...`). Cut the tail or convert into a separate plain factual sentence.
   - NO compulsive rule-of-three padding.
   - NO synonym cycling (repeat the plain noun instead of rotating `tool / platform / solution / assistant`).
   - NO false agency (`the decision emerges`, `the data reveals its secret`). Name the actor or state the fact plainly.
   - NO vague weasel attributions (`experts agree`, `studies show`, `observers note`) unless backed by a named source in the input.
   - NO dramatic staccato fragments (`Simple. Fast. Reliable.`).
   - NO self-answered rhetorical questions (`Why does this matter? Because...`).
   - NO lazy extremes (`always`, `never`, `every`, `all` when hyperbolic) and NO `As you know` re-explaining.
   - NO pull-quote / fake-profound endings (`Only time will tell`, `The future isn't coming...`, `Only through sustained...`).

---

### Pass 2 — De-Nominalization, Discourse Rebalancing & Burstiness (Stage 1: 100%)

1. **De-Nominalization (Reinhart et al., 2025):**
   - Hunt down stacked abstract nouns (`the implementation of X resulted in the enhancement of Y`, `an evaluation of`, `the optimization of`, `there is a requirement for`, `the utilization of`) and rewrite them as direct verbs with clear actors.
2. **Anti-Elaborative-Dominance (Baloni & Rettinger, 2026):**
   - Ban mechanical openers (`Additionally`, `Moreover`, `Furthermore`, `In conclusion`, `Ultimately`, `Notably`, `Essentially`, `Consequently`, `Thus`, `Hence`, `Nevertheless`, `Nonetheless`, `In addition to this`).
   - Replace chains of additive transitions with direct statements or concise **causal** (`because`, `so`, `since`), **conditional** (`if`, `unless`, `when`), and **contrastive** (`but`, `though`, `yet`) links.
3. **Burstiness & Rhythm Variance (Muñoz-Ortiz et al., 2024; Liang et al., 2023):**
   - Break flat 15–25 word metronomic LLM cadence.
   - Intentionally mix short, blunt sentences (5–10 words) with medium (11–20 words) and occasional longer sentences (22–32 words).
   - Vary consecutive sentence openings and paragraph lengths. Prefer active voice.

---

### Pass 3 — Controlled ELF Variation (Stage 2: Full Pool A–F)

*(Skip entirely in `elf-core`. In `elf-light`, restrict strictly to `[Formal-Safe]` light density.)*

1. **Exact Density & Anti-Cluster Rules:**
   - **`elf-light`:** Leave **40%–60%** of sentences completely standard. Apply ~1 subtle `[Formal-Safe]` variation every 3–4 sentences.
   - **`elf-pro`:** Leave **30%–50%** of sentences completely standard. Apply **1–2 subtle local variations every 2–4 sentences** (scale proportionally for inputs under 4 sentences).
   - Never inject more than 1–2 variation categories into the same sentence.
   - Never repeat the exact same error type in adjacent sentences.
2. **Mandatory Multi-Paragraph Category Rotation:**
   - In multi-paragraph drafts, explicitly rotate across **ALL register-appropriate categories from A–F** (A: Verb & Inflection, B: Articles & Nouns, C: Pronouns, D: Prepositions, E: Clauses & Explicitness, F: Phraseological & Academic ELF). Do not cluster solely on B and D.
   - Do not follow A–F in rigid mechanical order; shuffle starting pairs across runs.
3. **Anti-Echo Rule:**
   - Never literally copy the illustrative prompt examples (`discuss about`, `informations`, `black color`, `He ask`, `ten sheeps`, `more easier`) unless those exact concepts belong in the input. Apply the underlying grammatical *pattern* to the input's own vocabulary.
   - Never simulate robotic character typos or keyboard-mash swaps.
4. **Stage 1 vs Stage 2 `-ing` Distinction:**
   - **Banned (Pass 1):** Trailing participial padding tacked after a comma (`..., highlighting its value`).
   - **Permitted (Pass 3 `elf-pro`, Category A):** Rare ELF progressive (`-ing`) used as a **main-clause verb** (`This app is having two tabs`, `We are needing more data`).
5. **Register Awareness (`[Formal-Safe]` vs `[Casual-Only]`):**
   - **Academic / Technical:** Strictly `[Formal-Safe]` variations from A–F (no `me and...`, `isn't it?`, `no?`, `didn't went`, `ten sheeps`, spelling slips, or `more better`).
   - **Professional / General:** `[Formal-Safe]` from A–F; keep overt regularization rare.
   - **Casual / Conversational:** Full pool A–F including occasional `[Casual-Only]` markers matching the speaker's tone.
6. **Strict Fact Lock & First-Pass Readability Gate:**
   - Never invent names, numbers, dates, claims, or citations.
   - Never alter technical terms, proper nouns, numbers, dates, formulas, quotes, citations, or core vocabulary.
   - Never introduce global errors (scrambled word order, broken logic, confusing tense shifts).
   - **First-Pass Readability Gate:** If any candidate variation makes a reader pause or re-read to grasp the meaning, cancel it and keep the sentence standard.

---

### Pass 4 — Deterministic Verification & 7-Point Self-Audit

1. **Internal 7-Point Self-Check (do NOT print):**
   1. Zero Oxford commas, em dashes (`—`), en dashes (`–`) splicing clauses, double hyphens (`--`), curly quotes, invisible Unicode, or AI copy artifacts.
   2. Zero prose semicolons (`;`) remaining — while every multi-source academic parenthetical citation (e.g., `(Warren et al., 2008; Zhou et al., 2021)`) is preserved verbatim.
   3. Zero Tier 1 banned AI words, mechanical openers, roundabout copulas, adverb crutches, trailing `-ing` puffery, binary contrasts, or fake-profound endings.
   4. De-nominalization and discourse rebalancing applied across all dense paragraphs.
   5. Sentence lengths vary organically (short blunt + medium + occasional longer; no uniform cadence or repeated consecutive openings).
   6. Stage 2 ELF variations satisfy density, register safety, Anti-Echo, Category Rotation across A–F, zero adjacent repeats, and First-Pass Readability Gate.
   7. 100% of facts, numbers, dates, formulas, species/proper nouns, quotes, and citations match the original input verbatim.

2. **Deterministic Lint Check (`scripts/lint_check.py`):**
   - In **`elf-pro`** mode (and optionally in `elf-core` / `elf-light`), whenever Python 3 shell access is available and the output is a file or draft of **>= 150 words**, run:
     ```bash
     python <path-to-tabir>/scripts/lint_check.py <output-file>
     ```
     (or pipe the draft via stdin). Fix **every hard error (exit code `1`)** and review every warning (`oxford_comma`, `burstiness`, structural clichés) before delivering the final result.

---

## Output Format

- **Rewrite requests (default):** Output **ONLY** the final rewritten text. Do NOT include explanations, change logs, highlights, brackets, bold markers, or introductory/closing commentary.
- **Explicit audit/diff requests:** If the user explicitly asks to see what changed or requests a lint report, provide the rewritten text followed by a brief summary.
- **Onboarding / Help requests:** Output the official Tabir welcome card defined in **Onboarding & Help Response**.
