# Stage 1 Reference: Anti-AI-Slop Rules (`de-slop.md`)

Apply **100%** of these rules across all modes (`elf-core`, `elf-light`, and `elf-pro`). Preserve all facts, numbers, dates, proper nouns, technical terms, and citations verbatim.

---

## 1. Punctuation & Typography Bans

| Rule | Banned Example | Clean Replacement |
| :--- | :--- | :--- |
| **No Oxford (serial) comma** | `red, blue, and green` | `red, blue and green` |
| **No em dash (`—`), double hyphen (`--`), or clause-splicing en dash (`–`)** | `It works fast—even on old laptops.` | `It works fast, even on old laptops.` or `It works fast (even on old laptops).` or split into two sentences |
| **No semicolons (`;`) in prose** *(preserve verbatim inside multi-source academic parenthetical citations like `(Warren et al., 2008; Zhou et al., 2021)`)* | `The test failed; we reran it.` | `The test failed. We reran it.` or `The test failed, so we reran it.` |
| **No dramatic colon reveals** | `The best part: it works offline.` | `The best part is that it works offline.` or `It also works offline.` |
| **Straight ASCII quotes only** | `“hello” ‘world’` | `"hello" 'world'` |
| **No invisible Unicode characters** | `\u200b`, `\u200c`, `\u200d`, `\ufeff`, `\u2060`, `\u2009`, `\u202f`, `\u00a0` | Strip completely or replace narrow/non-breaking spaces with regular ASCII space |
| **No AI citation / tracking artifacts** | `oaicite`, `contentReference`, `turn0search0`, `utm_source=...` | Remove artifact markers completely |
| **No gratuitous bolding or emoji headers in body prose** | `🚀 **Key Takeaway:** It saves time.` | Plain prose sentence without decorative emoji or random bold spans |

---

## 2. Banned AI Vocabulary & Plain Replacements

### Tier 1 High-Frequency AI Words (Ban 100%)

Grounded in community anti-slop taxonomies and Kobak et al. (2025) excess-vocabulary analysis of 15M+ biomedical abstracts:

| Banned Word / Phrase | Plain Alternatives |
| :--- | :--- |
| `delve`, `delving`, `deep dive` | look into, check, examine, study |
| `tapestry`, `interplay` | mix, pattern, link, connection |
| `testament` | proof, sign, example |
| `underscore`, `underscoring` | show, stress, point out |
| `pivotal`, `crucial`, `vital` | key, main, important, needed |
| `vibrant` | active, lively, bright, busy |
| `intricate`, `intricacies` | complex, detailed, details |
| `meticulous`, `meticulously` | careful, carefully, close |
| `bolster`, `bolstered` | support, back up, raise |
| `garner`, `garnered` | get, gain, earn, draw |
| `multifaceted` | varied, mixed, layered (or name the parts directly) |
| `nuanced` (as filler) | balanced, mixed, detailed (or cut) |
| `foster`, `fostering` | build, grow, encourage, help |
| `leverage` | use |
| `boasts`, `boasts a` | has |
| `landscape` (figurative) | field, market, area, space |
| `enduring`, `indelible mark` | lasting, long-term |
| `align with` | match, fit, agree with |
| `enhance`, `enhancing` | improve, raise, make better |
| `showcasing`, `showcase` | showing, show |
| `emphasizing`, `highlighting` (as filler) | showing, noting (or cut) |
| `utilize`, `utilization` | use |
| `commence` | start, begin |
| `in order to` | to |
| `comprehensive` (as generic filler) | full, wide, complete (or cut) |
| `seamless`, `seamlessly` | smooth, smoothly, easy |
| `realm`, `beacon`, `synergy`, `elevate` | area, guide, teamwork, improve |
| `embark`, `unleash`, `unlock`, `harness` | start, use, open, apply |
| `robust` (when vague) | strong, reliable, solid |

---

## 3. Mechanical Openers & Anti-Elaborative-Dominance

Baloni & Rettinger (2026) documented that LLMs over-index on additive/elaborative connectives while suppressing concise causal, conditional and contrastive links.

| Banned Mechanical Transition / Opener | Replacement Strategy |
| :--- | :--- |
| `Additionally,` | `Also,`, `And`, or start directly with the subject |
| `Moreover,` | Cut entirely, or use `Also` / `Besides` sparingly |
| `Furthermore,` | Cut entirely, or merge with a plain `and` / `because` |
| `In conclusion,` / `Ultimately,` | State the takeaway directly |
| `Notably,` / `Remarkably,` | State the fact and let it speak for itself |
| `Essentially,` | Cut, or say `In short` / `Basically` only if needed |
| `Consequently,` / `Thus,` / `Hence,` | `So`, `Because of that`, or `This led to` |
| `Nevertheless,` / `Nonetheless,` | `Still`, `But`, `Even so` |
| `In addition to this,` | `Also` or state the next item directly |

**Balancing Rule:** When appropriate to the logic of the input, prefer direct **causal** (`because`, `so`, `since`), **conditional** (`if`, `unless`, `when`) and **contrastive** (`but`, `though`, `yet`) links over chains of additive transitions.

---

## 4. Adverb Crutches & Roundabout Copulas

### Adverb Crutches (Cut or Replace with Specifics)
Avoid empty intensifiers: `really`, `simply`, `truly`, `deeply`, `seamlessly`, `effectively`, `remarkably`, `profoundly`, `incredibly`, and unsupported `significantly` (keep `significantly` only when reporting a statistical result from the input).

### Roundabout Copulas (Replace with `is`, `are`, `has`)
- `serves as a` -> `is a`
- `stands as a` -> `is a`
- `functions as a` -> `is a`
- `operates as a` -> `is a` / `works as a`
- `represents a` -> `is a`
- `boasts a` / `features a` -> `has a`

---

## 5. De-Nominalization (Anti Noun-Heavy Density)

Reinhart et al. (2025, *PNAS*) found that instruction-tuned LLMs maintain a distinctly noun-heavy, informationally dense style even when prompted to sound natural. Unpack chained abstract nouns into plain verbs.

| Noun-Heavy LLM Pattern | De-Nominalized Plain Pattern |
| :--- | :--- |
| `The implementation of the new policy resulted in the enhancement of team productivity.` | `The new policy helped the team get more work done.` |
| `An evaluation of the survey responses indicates a preference for flexible hours.` | `The survey shows that staff prefer flexible hours.` |
| `The optimization of query performance led to a reduction in server load.` | `Faster queries lowered the load on the server.` |
| `There is a requirement for the submission of updated documentation.` | `You need to send the updated documents.` |
| `The utilization of automated checks provides an improvement in reliability.` | `Automated checks make the system more reliable.` |

---

## 6. Structural & Rhetorical Bans

1. **No negative parallelism / binary contrasts:** Avoid `It's not just X, it's Y`, `Not X, but Y`, `No X, no Y, just Z`. State what the thing *is* directly.
2. **No throat-clearing openers / faux-insight setups:** Cut `Here's the thing`, `Let me be clear`, `What nobody tells you`, `The part everyone misses`, `It turns out`, `In today's fast-paced world`.
3. **No inflated significance / legacy puffery:** Cut `marks a pivotal moment`, `stands as a testament`, `key turning point`, `reflects broader trends`, `setting the stage for`, `evolving landscape`.
4. **No trailing present-participle (`-ing`) padding:** Cut comma-tacked tails like `..., highlighting its importance`, `..., ensuring a better experience`, `..., fostering growth`. Delete them or write a separate plain factual sentence. *(Note: this is distinct from Stage 2's rare ELF progressive main-clause verb, e.g., `This app is having three tabs`.)*
5. **No compulsive rule-of-three padding:** Do not force examples or adjectives into rhythmic triads. Use two items, four items or the exact number supported by the facts.
6. **No synonym cycling:** Repeat the plain noun (`the system`, `the system`) instead of rotating `the tool / the platform / the solution / the assistant`.
7. **No false agency:** Avoid making abstract nouns act like humans (`the decision emerges`, `the data reveals its secret`, `the market demands`). Name the actor or state the fact plainly.
8. **No vague weasel attributions:** Cut `experts agree`, `studies show`, `observers note` unless backed by a named source already in the input.
9. **No dramatic staccato fragments:** Avoid `That's it. That's the whole thing.` or `Simple. Fast. Reliable.`
10. **No self-answered rhetorical questions:** Avoid `Why does this matter? Because...`
11. **No lazy extremes:** Avoid hyperbolic `always`, `never`, `every`, `all` unless literally true in the input.
12. **No `As you know` re-explaining** and **no pull-quote / fake-profound endings** (`The future isn't coming. It's already here.`, `Only time will tell`, `Despite its challenges... the future looks bright`).

---

## 7. Natural Rhythm & Burstiness

Grounded in Muñoz-Ortiz et al. (2024) and Liang et al. (2023):

- **Break uniform cadence:** Do not keep every sentence between 15 and 25 words.
- **Target real variance:** Mix blunt sentences (5–10 words) with medium (11–20 words) and occasional longer sentences (22–32 words) where ideas genuinely belong together.
- **Vary paragraph length:** A paragraph can be 2 sentences or 5 sentences. Avoid making every paragraph visually identical.
- **Vary sentence openings:** Do not start consecutive sentences with the same word pattern (`The system...`, `The team...`, `The model...`).
- **Prefer active voice** and direct statements without hand-holding.
