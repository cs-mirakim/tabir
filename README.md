# Tabir

> **Tabir** *(Malay: curtain, screen or protective divider)* is a single-file, zero-word-limit **Agent Skill** that rewrites AI-generated English text into natural, non-slop **English as a Lingua Franca (ELF)** prose.

- **Repository:** [github.com/cs-mirakim/tabir](https://github.com/cs-mirakim/tabir)
- **One goal, one file, zero modes to configure:** Just install `SKILL.md` and paste your text. Keeping the entire instruction set inside one direct, standalone file prevents context dilution and keeps AI agents focused.
- **No word limits, no SaaS paywalls:** Runs directly inside your own AI agent (Antigravity, Claude Code, Cursor, GitHub Copilot, Codex and other `SKILL.md`-compatible agents).
- **Fact-safe & readable:** Keeps all facts, numbers, dates, proper nouns, technical terms and academic citations intact (including standard APA multi-source semicolons such as `(Warren et al., 2008; Zhou et al., 2021)`).

---

## Install

### Option 1 (Recommended): AI-Assisted Install

Copy and paste **one line** into your AI agent's chat. Your agent will **ask whether you want a project-level or global install**, install Tabir for you, read `skills/tabir/SKILL.md` and show the official Tabir welcome guide.

**Bahasa Melayu:**
```text
Pasang skill Tabir dari https://github.com/cs-mirakim/tabir. Tanya saya dulu sama ada nak pasang untuk projek semasa sahaja atau secara global, kemudian baca skills/tabir/SKILL.md dan paparkan mesej onboarding rasmi Tabir.
```

**English:**
```text
Install the Tabir skill from https://github.com/cs-mirakim/tabir. First ask me whether I want a project-level or global install, then read skills/tabir/SKILL.md and display the official Tabir onboarding card.
```

---

### Option 2: Terminal / CLI Install (`npx skills`)

Use the open Agent Skills CLI (`skills.sh`):

```bash
# Project-level install (creates .agents/skills/tabir/ or your agent's skill folder inside this project)
npx skills add cs-mirakim/tabir

# Global install (keeps project folders clean and makes Tabir available in all projects)
npx skills add cs-mirakim/tabir --global
```

After a CLI install, type **`tabir`** or **`tabir help`** in your agent chat anytime to view the welcome card.

**Manual copy:** Clone or download this repo and copy `skills/tabir/` into your agent's skill directory (for example, `.agents/skills/tabir/` for workspace scope or `~/.gemini/config/skills/tabir/` / `~/.agents/skills/tabir/` for global scope).

---

## Quick Usage

No mode flags needed — paste your text directly:

```text
Guna tabir pada teks ni: <tampal teks>
Rewrite this section with tabir: <paste text>
tabir help
```

---

## How Tabir Works

Tabir runs a concise **two-stage rewrite** directly from one standalone `SKILL.md`:

- **Stage 1 (Global De-Slop — 100%):** Strips Oxford commas, em/en dashes, prose semicolons (preserving `;` inside multi-source academic parenthetical citations), curly quotes, invisible Unicode, excess LLM vocabulary (Kobak et al., 2025), mechanical openers, diplomatic over-hedging, dense abstract nominalizations (`-tion/-ment/-ity` noun clusters), roundabout copulas, trailing `-ing` puffery, binary contrasts, uniform `- Bold Label:` bullet lists and punchy blog-style rewrite phrasing. It also breaks the original paragraph skeleton so text is not a 1-to-1 paraphrase, while preserving length contrast (burstiness) across short and multi-clause academic sentences.
- **Stage 2 (Consistent, Randomized ELF Low-Impact Variation):** Leaves 30%–40% of sentences completely standard while spreading subtle, register-aware local variations (Categories A–E) evenly across every paragraph (no 3+ consecutive standard sentences), keeping every sentence clear on the first read.

---

## Realistic Expectations & Iterative Workflow

Be honest with yourself on the first pass — no single prompt can guarantee an identical score on every document type. Scores depend heavily on **genre, document format and how rigid the original AI outline is**:

| Document Type | Typical First-Pass Range | Why |
|---|---|---|
| **Empirical science / data-heavy prose** | **~25% – 45%** | Concrete facts, numbers, species names and citations naturally lower predictability |
| **Technical / project reports** | **~45% – 60%** | Short prose total (~1,500–2,000 words), tables/code padding and `- Bold Label:` bullet templates |
| **Abstract policy / ethics essays** | **~65% – 85%** | Highly predictable topic phrasing (*"AI in education"*) and rigid textbook outlines |

### What to Do If the First Pass Is Still High

Do **not** blindly re-run the whole document from scratch. Instead:

1. **Share your AI detection report (PDF or screenshot)** back with your AI agent.
2. Ask the agent to rewrite **only the highlighted sections** while keeping all passing (unhighlighted) paragraphs verbatim and continuing to apply Tabir rules.
3. For stubborn paragraphs (such as *Conclusions*, *Recommendations* or *Limitations*), ask the agent to rebuild the paragraph order from your own point of view instead of echoing the original outline.

> **Note:** Asking your agent to fix a document based on a report **only edits that document** — your installed `SKILL.md` file stays completely unchanged unless you explicitly ask to modify it or re-pull an update from GitHub.

---

## Repository Structure

```text
tabir/
├── README.md
├── LICENSE
├── .gitignore
└── skills/
    └── tabir/
        └── SKILL.md    # Standalone, direct two-stage Tabir skill
```

---

## Upstream Inspirations

Tabir's Stage 1 rules build upon patterns pioneered by these open-source projects:

- [`conorbronsdon/avoid-ai-writing`](https://github.com/conorbronsdon/avoid-ai-writing) — categorized AI-writing tells, tiered word replacements, em-dash bans, cadence uniformity and invisible Unicode cleanup.
- [`hardikpandya/stop-slop`](https://github.com/hardikpandya/stop-slop) — cutting throat-clearing openers, binary contrasts, false agency, lazy extremes and metronomic rhythm.
- [`blader/humanizer`](https://github.com/blader/humanizer) — Wikipedia *Signs of AI writing* patterns with strict fact and number preservation.
- [`petergyang/no-ai-slop`](https://github.com/petergyang/no-ai-slop) — eliminating colon reveals, synonym cycling, dramatic fragments and cliché endings.
- [`haidrrrry/humanize-ai-writing`](https://github.com/haidrrrry/humanize-ai-writing) — straight ASCII quotes, forced rule-of-three removal and AI copy-artifact cleanup.

---

## Academic & Linguistic Basis (APA 7th)

> **Terminology note:** Tabir frames Stage 2 variations around **low-impact morphosyntactic variation**, **local errors** and **ELF lexicogrammatical features**, rather than arbitrary mistakes.

### English as a Lingua Franca (ELF) & Error Analysis

1. Björkman, B. (2013). *English as an academic lingua franca: An investigation of form and communicative effectiveness*. De Gruyter Mouton. https://doi.org/10.1515/9783110279542
2. Breiteneder, A. (2009). English as a lingua franca in Europe: An empirical perspective. *World Englishes*, *28*(2), 256–269. https://doi.org/10.1111/j.1467-971X.2009.01589.x
3. Burt, M. K., & Kiparsky, C. (1972). *The gooficon: A repair manual for English*. Newbury House.
4. Cogo, A., & Dewey, M. (2012). *Analysing English as a lingua franca: A corpus-driven investigation*. Bloomsbury Publishing.
5. Jenkins, J. (2007). *English as a lingua franca: Attitude and identity*. Oxford University Press.
6. Lennon, P. (1991). Error: Some problems of definition, identification, and distinction. *Applied Linguistics*, *12*(2), 180–196.
7. Mauranen, A. (2012). *Exploring ELF: Academic English shaped by non-native speakers*. Cambridge University Press.
8. Pitzl, M.-L. (2018). *Creativity in English as a Lingua Franca: Idiom and metaphor*. De Gruyter Mouton. https://doi.org/10.1515/9781501510083
9. Ranta, E. (2006). The 'attractive' progressive – Why use the -ing form in English as a Lingua Franca? *Nordic Journal of English Studies*, *5*(S2), 95–116. https://doi.org/10.35360/njes.13
10. Seidlhofer, B. (2004). Research perspectives on teaching English as a lingua franca. *Annual Review of Applied Linguistics*, *24*, 209–239.

### Computational Linguistics & AI Stylometry

11. Baloni, A., & Rettinger, A. (2026). Discourse-structural noise in LLM-generated explanations. *Proceedings of WNUT / ACL*.
12. Kobak, D., González-Márquez, R., Horvát, E.-Á., & Lause, J. (2025). Delving into LLM-assisted writing in biomedical publications through excess vocabulary. *Science Advances*, *11*(27), eadt3813. https://doi.org/10.1126/sciadv.adt3813
13. Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J. (2023). GPT detectors are biased against non-native English writers. *Patterns*, *4*(7), 100779. https://doi.org/10.1016/j.patter.2023.100779
14. Muñoz-Ortiz, A., Gómez-Rodríguez, C., & Vilares, D. (2024). Contrasting linguistic patterns in human and LLM-generated news text. *Artificial Intelligence Review*, *57*(10), 265. https://doi.org/10.1007/s10462-024-10903-2
15. Reinhart, A., Markey, B., Laudenbach, M., Pantusen, K., Yurko, R., Weinberg, G., & Brown, D. W. (2025). Do LLMs write like humans? Variation in grammatical and rhetorical styles. *Proceedings of the National Academy of Sciences (PNAS)*, *122*(8), e2422455122. https://doi.org/10.1073/pnas.2422455122
16. Zamaraeva, O., Flickinger, D., et al. (2025). Comparing LLM-generated and human-authored news text using formal syntactic theory. *Proceedings of the Association for Computational Linguistics (ACL)*.

---

## License

Released under the [MIT License](./LICENSE).
