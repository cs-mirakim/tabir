# Tabir

> **Tabir** *(Malay: curtain, screen or protective divider)* is a zero-word-limit **Agent Skill** that strips robotic AI writing patterns and optionally introduces subtle, research-backed **English as a Lingua Franca (ELF)** variations so English drafts read naturally on the very first pass.

- **Repository:** [github.com/cs-mirakim/tabir](https://github.com/cs-mirakim/tabir)
- **No word limits, no SaaS paywalls:** Runs directly inside your own AI agent (Antigravity, Claude Code, Cursor, GitHub Copilot, Codex and other `SKILL.md`-compatible agents).
- **Fact-safe & readable:** Keeps 100% of facts, numbers, dates, proper nouns, technical terms and citations intact.

---

## Install

### Option 1 (Recommended): AI-Assisted Install

Copy and paste **one line** into your AI agent's chat. Your agent will **ask whether you want a project-level or global install**, install Tabir for you, read `SKILL.md` and automatically display the official Tabir welcome guide.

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

After a CLI install, type **`tabir`** or **`tabir help`** in your agent chat anytime to view the official onboarding card.

**Manual copy:** Clone or download this repo and copy `skills/tabir/` into your agent's skill directory (for example, `.agents/skills/tabir/` for workspace scope or `~/.gemini/config/skills/tabir/` / `~/.agents/skills/tabir/` for global scope).

---

## 3-Tier Mode Architecture

If you do not specify a mode, Tabir defaults to **`elf-pro`**.

| Mode | Tier | Stage 1 (De-Slop) | Stage 2 (ELF Variation) | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **`elf-core`** | Tier 1 | **100% Active** (includes De-Nominalization, Anti-Elaborative-Dominance & Burstiness) | **OFF (0%)** — standard grammar throughout | Client emails, official reports, polished business copy |
| **`elf-light`** | Tier 2 | **100% Active** | **`[Formal-Safe]` only** (~1 subtle variation per 3–4 sentences; 40%–60% standard sentences) | Academic drafts, essays, LinkedIn posts, professional articles |
| **`elf-pro`** *(Default)* | Tier 3 | **100% Active** (full rules + aggressive De-Nominalization & Anti-Elaborative-Dominance) | **Full Pool A–F**, Register-Aware, Anti-Echo & Category Rotation (1–2 subtle variations per 2–4 sentences; 30%–50% standard sentences) | Full optimized masterprompt engine for maximum naturalness |

### Quick Usage Examples

```text
Guna tabir mode elf-pro pada teks ni: <tampal teks>
Use tabir in elf-light mode for this abstract: <paste text>
De-slop this email with tabir elf-core: <paste text>
tabir help
```

---

## Before & After Example

**Original AI Slop:**
> Moreover, the implementation of the new analytics platform serves as a pivotal turning point for small businesses—enabling teams to delve into customer data, track retention, and optimize marketing spend, thereby highlighting its crucial importance in today's evolving landscape.

**`elf-core` (Stage 1 only — clean & standard):**
> The new analytics platform is a big step for small businesses. Teams can check customer data, track retention and adjust their marketing budget without much friction.

**`elf-light` (Stage 1 + light `[Formal-Safe]` ELF):**
> The new analytics platform is a big step for small businesses. Teams can check customer data, track retention and adjust their marketing budget more easily. They also discuss about these findings in weekly meetings to plan the next campaign.

**`elf-pro` (Full engine — De-Slop + burstiness + controlled ELF A–F):**
> The new analytics platform is a big step for small business. It lets teams check customer data, track retention and adjust marketing budget quickly. Because the dashboard is having clear reports, managers can make a decision without waiting for outside help.

---

## Deterministic Lint Check (`scripts/lint_check.py`)

LLMs occasionally slip past a long rule list and leave an em dash, semicolon or banned AI word behind. Tabir includes a zero-dependency Python 3 lint script to verify rewritten text deterministically:

```bash
# Check a file
python skills/tabir/scripts/lint_check.py draft.txt

# Check from stdin
cat draft.txt | python skills/tabir/scripts/lint_check.py

# Output structured JSON
python skills/tabir/scripts/lint_check.py draft.txt --json
```

**Checks performed:**
- Hard errors (exit code `1`): em dashes (`—`), en dashes (`–`), double hyphens (`--`), semicolons (`;`), curly quotes (`“ ” ‘ ’`), invisible Unicode characters, AI citation/tracking artifacts, Tier 1 banned AI vocabulary and mechanical sentence openers.
- Warnings (exit code `0` if no hard errors): heuristic Oxford comma patterns and low sentence-length burstiness (std dev `< 3.5` across 4+ sentences).

---

## How Tabir Is Structured

```text
tabir/
├── README.md
├── LICENSE
├── .gitignore
└── skills/
    └── tabir/
        ├── SKILL.md                     # Onboarding card, 3-tier modes & 2-stage protocol
        ├── references/
        │   ├── de-slop.md               # Stage 1 full rules, replacements & de-nominalization
        │   └── elf-variations.md        # Stage 2 pool (A–F), tags, rotation & anti-echo
        └── scripts/
            └── lint_check.py            # Zero-dependency Stage 1 & burstiness checker
```

---

## Upstream Inspirations

Tabir's Stage 1 rules and skill architecture build upon patterns pioneered by these open-source projects:

- [`conorbronsdon/avoid-ai-writing`](https://github.com/conorbronsdon/avoid-ai-writing) — categorized AI-writing tells, tiered word replacements, em-dash bans, cadence uniformity and invisible Unicode cleanup.
- [`hardikpandya/stop-slop`](https://github.com/hardikpandya/stop-slop) — cutting throat-clearing openers, binary contrasts, false agency, lazy extremes and metronomic rhythm.
- [`blader/humanizer`](https://github.com/blader/humanizer) — Wikipedia *Signs of AI writing* patterns with strict fact and number preservation.
- [`petergyang/no-ai-slop`](https://github.com/petergyang/no-ai-slop) — eliminating colon reveals, synonym cycling, dramatic fragments and cliché endings.
- [`haidrrrry/humanize-ai-writing`](https://github.com/haidrrrry/humanize-ai-writing) — straight ASCII quotes, forced rule-of-three removal and AI copy-artifact cleanup.
- [`ccf/humanize`](https://github.com/ccf/humanize) — pairing research-backed prose audits with zero-dependency local scanner scripts.
- [`kjmagnan1s/anti-slop`](https://github.com/kjmagnan1s/anti-slop) — consolidated anti-slop framework structure and style profiles.

---

## Academic & Linguistic Basis (APA 7th)

> **Terminology note:** Tabir frames Stage 2 variations around **low-impact morphosyntactic variation**, **local errors** and **ELF lexicogrammatical features**, rather than arbitrary mistakes.

### Computational Linguistics & AI Stylometry (Stage 1)

1. Baloni, A., & Rettinger, A. (2026). Discourse-structural noise in LLM-generated explanations. *Proceedings of WNUT / ACL*.
2. Kobak, D., González-Márquez, R., Horvát, E.-Á., & Lause, J. (2025). Delving into LLM-assisted writing in biomedical publications through excess vocabulary. *Science Advances*, *11*(27), eadt3813. https://doi.org/10.1126/sciadv.adt3813
3. Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., & Zou, J. (2023). GPT detectors are biased against non-native English writers. *Patterns*, *4*(7), 100779. https://doi.org/10.1016/j.patter.2023.100779
4. Muñoz-Ortiz, A., Gómez-Rodríguez, C., & Vilares, D. (2024). Contrasting linguistic patterns in human and LLM-generated news text. *Artificial Intelligence Review*, *57*(10), 265. https://doi.org/10.1007/s10462-024-10903-2
5. Reinhart, A., Markey, B., Laudenbach, M., Pantusen, K., Yurko, R., Weinberg, G., & Brown, D. W. (2025). Do LLMs write like humans? Variation in grammatical and rhetorical styles. *Proceedings of the National Academy of Sciences (PNAS)*, *122*(8), e2422455122. https://doi.org/10.1073/pnas.2422455122
6. Zamaraeva, O., Flickinger, D., et al. (2025). Comparing LLM-generated and human-authored news text using formal syntactic theory. *Proceedings of the Association for Computational Linguistics (ACL)*.

### English as a Lingua Franca (ELF) & Error Analysis (Stage 2)

7. Björkman, B. (2013). *English as an academic lingua franca: An investigation of form and communicative effectiveness*. De Gruyter Mouton. https://doi.org/10.1515/9783110279542
8. Breiteneder, A. (2009). English as a lingua franca in Europe: An empirical perspective. *World Englishes*, *28*(2), 256–269. https://doi.org/10.1111/j.1467-971X.2009.01589.x
9. Burt, M. K., & Kiparsky, C. (1972). *The gooficon: A repair manual for English*. Newbury House.
10. Cogo, A., & Dewey, M. (2012). *Analysing English as a lingua franca: A corpus-driven investigation*. Bloomsbury Publishing.
11. Jenkins, J. (2007). *English as a lingua franca: Attitude and identity*. Oxford University Press.
12. Lennon, P. (1991). Error: Some problems of definition, identification, and distinction. *Applied Linguistics*, *12*(2), 180–196.
13. Mauranen, A. (2012). *Exploring ELF: Academic English shaped by non-native speakers*. Cambridge University Press.
14. Pitzl, M.-L. (2018). *Creativity in English as a Lingua Franca: Idiom and metaphor*. De Gruyter Mouton. https://doi.org/10.1515/9781501510083
15. Ranta, E. (2006). The 'attractive' progressive – Why use the -ing form in English as a Lingua Franca? *Nordic Journal of English Studies*, *5*(S2), 95–116. https://doi.org/10.35360/njes.13
16. Seidlhofer, B. (2004). Research perspectives on teaching English as a lingua franca. *Annual Review of Applied Linguistics*, *24*, 209–239.

---

## License

Released under the [MIT License](./LICENSE).
