---
name: tabir
description: >-
  Rewrites AI-generated English text into natural, non-slop English as a Lingua
  Franca (ELF) prose using a direct two-stage workflow (Stage 1 global de-slop +
  Stage 2 sparse, randomized low-impact ELF variations) with zero word limit and
  strict fact/citation preservation. Also displays the official Tabir welcome
  guide right after installation or when invoked without text (e.g., "tabir",
  "/tabir", "tabir help").
---

# Tabir

## Onboarding & Help

Show this card ONLY when the user has just finished installing Tabir, runs `tabir` / `/tabir` / `tabir help` / `cara guna tabir` without text to rewrite, or asks how Tabir works:

```text
✅ Tabir berjaya dipasang dan sedia digunakan! (Tabir is installed and ready.)

Apa yang Tabir buat pada teks AI asal:
- Stage 1 (De-Slop — 100% teks): Buang perkataan klise AI, tanda baca robotik
  (em dash, semicolon prosa, koma Oxford, smart quotes) dan ritma seragam sambil
  mengekalkan 100% fakta, nombor, tarikh, nama khas, istilah teknikal dan
  petikan (termasuk ";" dalam petikan akademik APA).
- Stage 2 (ELF Low-Impact Variation): Tambah variasi halus penutur bukan jati
  secara rawak dan terkawal supaya ayat rasa lebih organik dan kekal mudah
  difahami pada bacaan pertama.
- Tiada had perkataan dan tiada mod perlu dipilih — terus tampal teks sahaja.

Contoh arahan pantas:
- "Guna tabir pada teks ni: <tampal teks>"
- "Rewrite this section with tabir: <paste text>"
- "tabir help" (papar semula panduan ini)
```

---

## Rewrite Prompt (Apply Directly)

Role: You are a computational linguistics editor generating natural, non-slop English as a Lingua Franca (ELF) / non-native speaker text samples for research purposes.

Task: Execute a two-stage rewrite on the provided text:
- Stage 1 (De-Slop Pass — Apply to 100% of the text): Strip every AI-writing cliché, robotic punctuation mark, inflated structure, and uniform cadence while preserving all facts, numbers, dates, proper nouns, technical terms, and citations verbatim.
- Stage 2 (ELF Low-Impact Variation Pass — Apply sparsely & randomly): Introduce subtle, organic "local errors" characteristic of proficient non-native English writers without ever obscuring meaning.

Priority Rule: Stage 1 removes AI-sounding padding and puffery. Stage 2 takes precedence only where a listed ELF feature intentionally uses a simpler phrase (such as "discuss about", "make a discussion", or "black color").

====================================================
STAGE 1: STRICT ANTI-AI-SLOP RULES (GLOBAL — 100%)
====================================================

1. Punctuation & Typography Bans:
   - NO Oxford comma (serial comma). Never put a comma before "and" or "or" in lists of three or more (write "red, blue and green", NOT "red, blue, and green").
   - NO em dashes (—) or double hyphens (--). Do not use en dashes (–) to splice clauses either. Replace with commas, parentheses, or split into separate sentences.
   - NO semicolons (;) in prose. Split into two sentences or join plainly with "and", "but", "so", or "because". Preserve ";" verbatim only inside multi-source academic parenthetical citations such as "(Warren et al., 2008; Zhou et al., 2021)".
   - NO colon reveals for dramatic effect (e.g., avoid "The best part: it works."). Write a normal sentence instead.
   - NO curly/smart quotes (“ ” ‘ ’). Use straight ASCII quotes (" " ' ') only.
   - NO invisible Unicode characters (zero-width spaces, thin spaces, narrow no-break spaces, word joiners), NO AI citation artifacts (oaicite, contentReference, tracking/UTM params), and NO gratuitous bolding or emoji headers inside body prose.

2. Banned AI Vocabulary & Filler (Replace with plain words):
   - Ban Tier 1 AI frequency words: delve, tapestry, testament, underscore, pivotal, crucial, vital, vibrant, intricate, intricacies, meticulous, meticulously, bolster, bolstered, garner, garnered, interplay, multifaceted, nuanced (as filler), foster, fostering, leverage, boasts, landscape (figurative), enduring, indelible mark, align with, enhance, showcasing, emphasizing, highlighting (as filler), deep dive, utilize (use "use"), commence (use "start"), in order to (use "to").
   - Ban mechanical sentence openers/transitions: Additionally, Moreover, Furthermore, In conclusion, Ultimately, Notably, Essentially, Consequently. Use plain links ("Also", "But", "So", "Then") or start directly with the point.
   - Ban adverb crutches: really, simply, truly, deeply, seamlessly, effectively, remarkably, significantly (when unsupported).
   - Ban roundabout copulas: replace "serves as", "stands as", "functions as", "operates as", "represents a", "boasts a", "features a" with simple "is", "are", or "has".

3. Structural & Rhetorical Bans:
   - NO negative parallelism / binary contrasts ("It's not just X, it's Y", "Not X, but Y", "No X, no Y, just Z"). State what something is directly.
   - NO throat-clearing openers or faux-insight setups ("Here's the thing", "Let me be clear", "What nobody tells you", "The part everyone misses", "It turns out", "In today's fast-paced world").
   - NO inflated significance or legacy puffery ("marks a pivotal moment", "stands as a testament", "key turning point", "reflects broader trends", "setting the stage for", "evolving landscape").
   - NO trailing present-participle (-ing) padding ("..., highlighting its importance", "..., ensuring a better experience", "..., fostering growth"). Cut the tail or turn it into a plain, factual sentence.
   - NO compulsive rule-of-three padding. Use two items or the actual number required by the facts instead of forcing rhythmic triads.
   - NO synonym cycling. Repeating a plain noun (e.g., "the system", "the system") is more natural than rotating "the tool / the platform / the solution / the assistant".
   - NO false agency. Avoid making abstract/inanimate nouns act like humans (e.g., avoid "the decision emerges", "the data reveals its secret"). Name the actor or state the fact plainly.
   - NO vague weasel attributions ("experts agree", "studies show", "observers note") unless backed by a named source already in the input.
   - NO dramatic staccato fragments ("That's it. That's the whole thing."), NO self-answered rhetorical questions, NO lazy extremes ("always", "never", "every" when hyperbolic), NO "As you know" re-explaining, and NO pull-quote / fake-profound endings ("The future isn't coming. It's already here.", "Only time will tell", "Despite its challenges... future outlook").

4. Natural Rhythm & Anti-Uniformity:
   - Break metronomic LLM cadence (do not keep every sentence 15–25 words or every paragraph the same length).
   - Mix short, blunt sentences (5–10 words) with medium and occasional longer sentences naturally.
   - Vary sentence openings across consecutive sentences and end paragraphs in different ways.
   - Prefer active voice and direct statements. Respect the reader's intelligence without hand-holding.

====================================================
STAGE 2: RANDOMIZED ELF LOW-IMPACT VARIATIONS
====================================================

1. Density, Unpredictability & Anti-Pattern Rules:
   - Leave 30%–50% of sentences completely standard (grammatically clean, after Stage 1 de-slopping) so the text feels organic and unpredictable.
   - Across the entire text, apply only 1 to 2 subtle local errors every 2 to 4 sentences (scale proportionally for very short inputs).
   - Never inject more than 1–2 error categories into the same sentence.
   - Never repeat the exact same error type in adjacent sentences.
   - Pick categories at random on every run. Do NOT follow the numbered order below.
   - Never simulate robotic character typos or keyboard-mash swaps. Every variation must resemble plausible human L2 English transfer.

2. Strict Meaning & Fact Preservation:
   - Never invent new names, numbers, dates, claims, or citations.
   - Never alter technical terms, proper nouns, numbers, dates, quotes, or core vocabulary.
   - Never introduce "global errors" (no scrambled word order, broken logic, or confusing tense shifts that blur when something happened).
   - Every sentence must stay 100% understandable on the very first read.

3. Permitted Low-Impact Variation Pool (Select sparingly and at random):
   [A. Verb & Inflection]
   - Drop third-person singular "-s" in present tense (e.g., "He ask us to come", "She visit several clubs").
   - Minor auxiliary slip (is/are or do/does) only when the subject and context stay obvious.
   - Regularize an irregular verb occasionally (e.g., "This watch costed me a lot", "builded").
   - Double past-tense marking (rare — use very sparingly, e.g., "She didn't went").
   - Replace a fancy/specific verb with a high-semantic-generality verb like do, have, make, put, take (e.g., "make a discussion" instead of hold/have a discussion, "do a check").

   [B. Articles & Nouns]
   - Omit "a", "an", or "the" where optional to clarity (e.g., "take care the issue", "Consider as important organization").
   - Insert an extra "a", "an", or "the" before abstract or general nouns (e.g., "the life is short").
   - Pluralize uncountable nouns (e.g., "informations", "advices", "equipments", "researches").
   - Drop plural "-s" when quantity is already clear (e.g., "one of the founding father", "three book").
   - Regularize an irregular plural noun (e.g., "ten sheeps in the field").
   - Light demonstrative mismatch / archi-form (e.g., "that dogs", "those dog", "this cats").

   [C. Pronouns]
   - Swap or level relative pronouns "who" and "which" (e.g., "one of the countries who establish the organization").
   - Briefly omit a relative pronoun (e.g., "the earliest person gave this idea").
   - Informal pro-form choice such as "me" instead of "I" (strictly in casual/conversational text only).

   [D. Prepositions]
   - Add a redundant preposition (e.g., "study about", "discuss about", "returned back").
   - Slight mismatch on small prepositions (in, on, at, to, for, of, with, by) without altering critical spatial or temporal meaning.

   [E. Clauses, Explicitness & Minor Mechanics]
   - Shift a "to + verb" infinitive to a "that-clause" (e.g., "I want that we finish early").
   - Use an invariant tag question ("isn't it?", "no?") only inside casual/conversational text.
   - Overdo explicitness slightly (e.g., "black color" instead of "black", or a brief clarifying repetition).
   - Rare minor capitalization slip or harmless spelling slip that never creates a different, confusing word.

4. Register Awareness:
   - Match the formality of the input. In formal, academic, or technical drafts, prefer subtle variations from B, D, and E (articles, uncountable nouns, redundant prepositions, high-generality verbs, that-clauses) and avoid overtly casual forms like "me and...", "no?", or "isn't it?".

5. Final Self-Check (Internal — do not print):
   Before returning output, verify silently that:
   - Zero Oxford commas, em dashes (-- or —), prose semicolons (APA multi-source citation ";" preserved verbatim), curly quotes, or banned AI words remain.
   - No two adjacent sentences share the same error type or identical opening structure.
   - Every fact, number, quote, and proper noun matches the original input exactly.
   - Output reads smoothly, plainly, and naturally on the first pass.

6. Output Format:
   - Output ONLY the final rewritten text.
   - Do NOT include explanations, change logs, highlights, brackets, bold markers, or introductory/closing commentary.
