# Voynich Research — Plain-English Summary of Tasks Run

**Updated:** 2026-12-31 | **Covers:** Patch log v2.13–v2.31 (Tasks 10–73a) + translator updates
**Source text:** Standard Voynich transcription (`ZL3b-n`: ~37,700 words across 227 pages, ~7,500 distinct word forms).

> **Important disclaimer:** None of these tasks have deciphered the Voynich Manuscript or proven any English word meanings (like *"boil"*, *"infuse"*, *"root"*, or *"star"*). What they *have* done is uncover—and rigorously stress-test—how the **writing system, word shapes, line layout, and patterns** actually work.

---

## Status legend
- ✅ **Confirmed** — held up under strict controls and follow-up checks.
- ⚠️ **Partial / Nuanced** — real pattern, smaller or narrower than first thought.
- ❌ **Refuted / Retracted** — tested and ruled out (or corrected after finding a bug).
- ⏸️ **On hold** — needs a quick bug-check or bigger sample before trusting.
- ⏳ **Not run yet** — queued.

---

## Quick glossary of terms used below
- **Gallows letters:** The four tall, looped Voynich letters written in EVA as `t`, `k`, `p`, and `f`.
- **Currier A / B:** Two broad writing "dialects" or styles in the manuscript (`A` is mostly earlier plant pages; `B` is the bath diagrams, starred recipes, and later plant pages).
- **Hands 1–5:** Five distinct scribes identified in the manuscript.
- **Liquid endings:** Words ending in `ol`, `or`, `al`, or `ar`.
- **Bench stems:** Very common word cores starting with `ch` or `sh` (e.g., `che`, `cho`, `she`).
- **Measure words:** Words ending in `aiin` or `ain` (plus standalone `aiin`).
- **Line-initial / line-final (LI / LF):** The very first or very last word on a physical line of parchment.
- **Comma (`,`) vs dot (`.`):** In `ZL3b-n`, a dot is a clear word space; a comma is an uncertain/tight space.

*(Note: **Tasks 1–9** were done in earlier notes not included in these patch files, though a few of their results—like `q-` acting as a prefix and `c-form` bench patterns—are referenced and re-tested below.)*

---

## Phase 1: Word Endings & Prefixes (Tasks 10–16)

| Task | What we asked | Plain-English result | Status |
|---|---|---|---|
| **10–11b** | How do `-s`, nasal endings (`-am/-om/-an/-on`), and `-y` fit together? | Early stats claiming `-s` and `-am` "avoid the same roots" were flawed by a bad baseline and were **retracted** (along with a claim that `-y` avoids nasal words). What survived: `-am/-om` strongly end lines, `-an/-on` are milder cousins of `-am/-om`, `-s` avoids line-ends, and `-y` attaches freely on the very outside of words. | ⚠️ Re-done cleanly in T12 |
| **12 (Thread 1)** | Do `-s` and `-am/-om` still split positions on identical liquid roots (`ol`, `al`, `dal`…)? | Yes—on the same roots, `-s` forms sit mid-line much more often, while `-am/-om` forms overwhelmingly sit at line-ends (~84%). | ✅ Confirmed |
| **12 (Thread 2)** | What does the `-s` ending actually *do*? | Tested three guesses (plural/count, "thereof" connector, number marker) by checking what comes *before* `-s`. Words with `-s` are followed by bare `aiin` **~10% of the time vs 1.5%** for the exact same roots without `-s`. That cleanly rules out connector and number-marker guesses and fits a **plural/count** marker (like *"X's, one measure"*). | ✅ Confirmed |
| **13** | Is `-air` / `-aiir` just a spelling variant of `-aiin`, or its own ending? | It is its **own slot**—used on ~120 different roots, and the most line-end-avoiding ending in the whole manuscript (~4% line-final). Supports keeping a separate gloss (like `"from"`). | ✅ Confirmed |
| **14** | Do `t/k/p/f` at the start of words act as interchangeable classes or totally unrelated words? | Across matching endings and sections, `t`, `k`, and `p` behave like positional twins—*except* they strongly prefer different **spots on the line** (`p` opens lines most often, then `t`, while `k` almost never does). | ✅ Confirmed (refined in T22b/26b) |
| **15** | Are there hidden, unknown middle-of-word pieces? | **No.** Once known prefixes, suffixes, `q-`, and doubled `i` strokes are stripped, only **8 one-off words** (0.02% of the book) remain unexplained in the middle. | ✅ Confirmed |
| **16** | Is word-initial `q-`/`qo-` just a prefix attached to ordinary words? | **Yes.** About **93%** of `q-` words exist without `q-` elsewhere in the book (and `q-` is almost never mid-word). Added to the master word-stripper. | ✅ Confirmed |

---

## Phase 2: Cracking the `-y` Family (Tasks 17–21)

| Task | What we asked | Plain-English result | Status |
|---|---|---|---|
| **17** | Are `-y`, `-ey`, `-edy`, `-dy`, and `-sy` the same ending or different slots? | Different. **`-edy`** clumps unevenly across pages (like topic-specific action words/verbs) and stays mid-line. **`-ey`** also stays mid-line. **Bare `-y`** is spread evenly across pages and leans toward line-ends (~22–24%). Earlier hype about special `c-form -y` endings turned out to be just a mix of these buckets. | ✅ Confirmed |
| **18** | Does bare `-y` mark the *result* of a preceding verb? And why do longer words pick `-y` over `-edy`? | **No** to "result of a verb"—bare `-y` actually *avoids* following verbs. Longer stems simply prefer the shorter `-y` ending over `-edy` (plus a real preference on multi-consonant stems). The rare **`-sy`** ending (72 words) jumps to *both* edges of lines. | ✅ Confirmed (`-sy` still ⏸️ provisional) |
| **19** | If bare `-y` isn't a verb state, what is it? | Best structural fit is a generic **noun/case-type ending** (it avoids verbs and acts like a noun). The multi-consonant boost wasn't caused by `c-form` shapes. | ✅ Confirmed (render updated in T21) |
| **20** | Does bare `-y` act as a linker, adjective, or number-helper? Is `-ey` an adjective? | **No to all of those.** Both sit neutrally next to nouns. On known verb-type stems, `-edy` and `-ey` dominate; on noun-type stems, only `-y` shows up. So `{bare/-y, -ey, -edy}` looks like a **3-way word-class paradigm** (noun / participle-like / verb). | ✅ Confirmed |
| **21** | Can splitting `-y` and `-ey` by host stem type recover any hidden extra meaning? | **No**—both halves behave identically. Decision: stop printing ugly tags like `[case-?]` or `[state]` in prose; let plain English inflection (verb vs participle vs noun) carry the difference silently. Keep `-sy` tentatively marked `(counted)`. | ✅ Confirmed |

---

## Phase 3: Rare Letters, `k/t`, `d`, and `r/l` (Tasks 22–24b)

| Task | What we asked | Plain-English result | Status |
|---|---|---|---|
| **22** | Why do single-letter unknowns (`g`, `b`, `u`, `n`, `m`, `x`, `z`, `j`, `v`, `k`, `t`, `p`, `f`, `d`, `r`) block translation? | **Most rare letters aren't hidden words:** `g` is almost always at the end of lines (~78%); `b` (13/13) *only* appears after `ee`/`eee` (a ligature); `u` is almost always word-final; standalone `n` (all 3) is line-final; `j` always touches `a/o/y`. Six margin/ring "key" pages (`f49v`, `f57v`, `f66r`, `f69r`, `f75v`, `f76r`) were verified, and `f49v`'s margin letters don't match the adjacent lines' first letters. Also confirmed **`p`/`f`** spike at openings and **`k`/`t`** alternate in 700 pairs. | ✅ Confirmed |
| **22b** | Does Currier A vs B really tilt `k` vs `t`? And do `qo-` and `o-` treat `k`/`t` differently? | The global A-vs-B tilt was largely a **section-mix illusion** (it even flips direction inside Herbal vs Pharma). **Real discovery:** `qo-` strongly prefers `k` over `t` (~3-to-1) in every section and line slot, while `o-` splits ~50/50. *(Note: the paragraph part of this task had a bug, fixed in Task 26b.)* | ✅ Confirmed (part fixed in T26b) |
| **22c** | What happens when we port the audited word-stripper into the HTML translator? | Eliminated **1,546** bogus brackets (`[n]`, `[q]`, `[r]`, `[d]`, `[m]`) with zero regressions, leaving `[d]` and `[r]` as the two biggest genuine open letters (plus the deliberate `[t]`/`[k]`/`[p]`/`[f]` placeholders). | ✅ Done |
| **23** | Is bare final `-d` just `-dy` with the `-y` dropped at the end of a line? Does it trigger `aiin` like `-s`? | **No**—overall `-d` and `-dy` sit at line-ends at the same rate (~22%). Most non-final `[d]` leftovers are stacked suffixes (`chedar`, `chedal`). Looked like `-d` weakly pulled `aiin` (2.4%), later killed as spacing noise in T27. A big jump in consonant+`d` was flagged for T28. | ✅ Confirmed (refined in T27/28) |
| **24 & 24b** | Is `r-` just a variant spelling of the `l-` prefix? | Mixed: `r-` attaches to **measure/liquid stems** (like `s-`/`d-`, e.g., `raiin`, `rain`, `ral`, `rar`), yet lives in the **same Bath & Starred-Recipe sections** as `l-` (and is almost never line-initial). Many `a`/`o`-preceded `r-`/`l-` cases turned out to be broken words (`do r` = `dor`, `o l` = `ol`). | ✅ Superseded by T41 |

---

## Phase 4: Lines, Paragraphs, Spaces, and Margins (Tasks 25–37)

| Task | What we asked | Plain-English result | Status |
|---|---|---|---|
| **25** | Do sentences wrap naturally from one line to the next? | **NO — the physical line is a hard boundary.** Word pairs *across* a line break are less predictable than chance shuffled lines. The `-s → aiin` link drops from **14.5% inside a line to 0% (0/114) across lines**, and `verb → qo-` drops from **35% straight down to baseline (~16%)**. | ✅ Confirmed |
| **26** | Do paragraphs follow a recipe arc (opener → verbs → closer)? | **Mostly no—and two weird apparent inversions appeared:** `daiin` seemed to dodge line 1 (later debunked in T29!), and `-am/-om` seemed to drop by half on paragraph-final lines (later debunked in T29/32!). Verbs (`-edy`) looked flat. | ⚠️ Refined in T26b/29/32 |
| **26b** | Fix Task 22b's buggy paragraph marker and re-test `p` and `f`. | Big correction: **`p`** marks word-1 of paragraphs, word-2+ of paragraph top lines (anywhere on a page), *and* body left edges. **`f`** specifically decorates the **top line of a page** (no body left-edge role). Neither is a regular content word `"begin"`. | ✅ Confirmed |
| **27** | Are uncertain spaces (`,`) just pen-lifts inside single words? | **Yes.** All four split/fusion zones (`a/o+r`, `a/o+l`, `d+y/o/s/l/ar/aiin`, `s/or/ar/r/ol+aiin`) land on commas **5.5–8× more often than normal**. Also killed Task 23's `-d → aiin` signal (mostly broken `d aiin` = `daiin`!). | ✅ Confirmed |
| **28** *(23b)* | Does dropping the vowel before *any* ending make words jump to line-end? | **No.** Bench clusters (`chd`, `shd`, `chs`, `chdy`) stay near the middle like vowel stems. The huge line-end jump belongs specifically to **liquid stems (`l/r` + ending: ~40–60% LF)** and **`y`-stems (~56–63% LF)**. | ✅ Confirmed |
| **29** | Are the Task-26 inversions real, or just because paragraph-final lines are shorter stubs? | **Three major updates:** (1) On `L1 word-1`, `daiin` wasn't missing—**~90% of the time it just wore a `p/f/t/k` prefix** (`podaiin`, `pchedaiin`, etc.), **retracting** "daiin dodges L1". (2) `-am` stays **~72% line-final even on short stubs** (it's a line-edge word, not right-margin squeeze). (3) Found a new **`-ain/-aiin → -aim/-aiim` line-end curl** (10× / 28× more common at line ends!). (4) **Bath** had **0/88** paragraph-final closers. (5) Bare liquids (`ol/or/al/ar`) plummeted at paragraph end. (6) Reconciled `p` word-1 counts (`44.7%` all `p` vs `27.7%` non-`pch`). | ✅ Confirmed (`CLOSER` width claim refined in T32) |
| **32** | Check `-am` per-word rate across line lengths, bare liquids, Starred-Recipe arc, and `-om` vs `-am`. | **`-am` occurs at a steady ~1.2–2.5% per word on *every* line length**—it only *looks* rarer at the end of short lines because shorter lines have fewer words! **Bare `ol/or/al/ar`** genuinely refuse to end paragraphs (**1.8%** vs **8.9%** mid-paragraph, **0/41** full-width!) despite normal frequency. **Retracted** Task 30's claim that `-am` shifts late in Starred Recipes (line-finality artifact). `-om` vs `-am` split rests on too few words (2 of 5 on one sheet, `f85`). | ✅ Confirmed (`-om` ⏸️ hold) |
| **33** | Is Bath's 0/88 closer ban real, or just short lines? | **Real—and even holds in single-word Bath labels** (`0/125` `-am`, vs 6–7% in Pharma/Zodiac labels!). Bath lines aren't tiny stubs (avg 6.2 words). | ✅ Confirmed |
| **34** | Clean check on `r-`'s left side, Currier jump, split codas, and `-s → aiin`. | `r-` shares the exact same left context as `l-` (~63% after `-y`, rarely line-initial). Clear-space (`.`) **`-s → aiin/ain` is *stronger* than before (~7.7×)**, and ~1 in 4 pairs are written fused elsewhere (`chosaiin`, `osaiin`, `shosaiin`). | ✅ Confirmed |
| **35** | Is the Bath ban caused by Hand 2 (the scribe), or by the Bath topic/register? | **Bath register, not the scribe.** Hand 2 writes *above-average* `-am` (`2.83%`) and `-Vs` (`1.96%`) everywhere *outside* Bath, yet drops both sharply *inside* Bath (`0.67%` and `0.89%`, and `0` `-aim/-aiim`!). | ✅ Confirmed |
| **36** | Does the paragraph-end liquid ban hit *all* liquid words, or only bare `ol/or/al/ar`? | **Only bare `ol/or/al/ar`.** Prefixed liquid words (`dol`, `chol`, `shol`, `otal`, `okal`…) are actually ***more* common** at paragraph end (`7.4% → 11.8%`) in all 5 sections! Bare liquids act like phrase-internal linkers/prepositions (and don't wrap into `aiin` on the next line). | ✅ Confirmed |
| **37** | Are commas intra-word pen-lifts across the *whole* book? Where do mid-line `-am` words sit? | **Yes**—across all ~30,000 word pairs, comma pairs form real known single words far more often than dot pairs (especially length ≥3: **25.4% vs 3.3%**, strongest on solo `r`/`l`). Mid-line `-am` words sit in **`-am … -am` closing sequences** (~7.5× chance) and avoid measures. | ✅ Confirmed |

---

## Phase 5: Semantic Tests (Plants, Zodiac, Recipes) — Mostly Nulls (Tasks 30–31, 38, 47, 53, 59)

| Task | What we asked | Plain-English result | Status |
|---|---|---|---|
| **30** | Do rare "plant-name" words from Herbal pages reappear in Pharma & Recipes? Is `oror` really "blood-red Alkanet"? | **No on `oror`**—it appears **0 times** on Herbal pages (`f55v.9` is actually two words `or or` in fresh `ZL3b-n`) and sits at line-ends 75% of the time. The Herbal→Pharma bridge shrank from 8× to ~1.5× once word frequency was matched. | ❌ `oror` retracted; bridge killed in T38/47 |
| **31** | Do Zodiac signs (`f70v–f73v`) group by the 4 medieval elements (Fire/Earth/Air/Water)? Do rare sign words cluster in Recipes? | **No.** Replicate pages of the *same* sign match very strongly (~0.98 similarity, proving the test works), yet **neighbouring pages** match more than **same-element signs**. No sign-specific recipe clustering ("melothesia") either. | ❌ Falsified (clean null) |
| **38 (b & c)** | What *are* the Task-30 "bridged words"? Why did `-edy` look early in Starred Recipes? | The top 20 "bridged words" were **generic B-dialect words and text-only `f58` index words**—virtually zero hits on Pharma jar labels. And `-edy`'s "early arc" is just a **slight jump on line 1** (`16.7%` vs `13–15%` elsewhere). | ✅ Confirmed |
| **47** | Clean re-test: strictly illustrated Herbal (`f1r–f57r`) → Pharma jar labels (`f88–f102`). | **Zero clean matches** (`0/10` after removing common prefixes and matching frequency). The 4 raw hits were ordinary generic words (`sary`, `otchar`, `olky`, `oldar`). **Plant-name bridge officially dead.** | ❌ Falsified |
| **53** | Do illustrated Herbal pages have *any* page-specific repeating words (even if they never recur elsewhere)? | **No word repeats 3+ times exclusively on one Herbal page (0!).** Just 12 transparent words repeated twice (vs ~7 expected by chance). | ❌ Effectively null |
| **59 a/b** | What about unique 2-word Herbal "plant names"? Or once-only header words on Line 1? | Two-word exclusive pairs: **null**. **Single unique words at Line 1, Word 1:** **real** (~2.4× more unique words even after stripping gallows prefixes). | ⚠️ Real modest header signal (see T63) |
| **63** | Are those unique Line-1 Word-1 Herbal openers genuinely new roots, or just reused roots with odd prefixes? | After removing uncertain `?` readings and matching fairly by length and rarity: **44 of 61 (72%)** have unique inner roots vs **56%** in the control (`fachys`, `shorodo` = unique; `tsheos`, `shedey` = recycled). | ⚠️ Modest real signal |

---

## Phase 6: The `l-/r-` Elision Breakthrough & Onset Partition (Tasks 38a, 39–69)

| Task | What we asked | Plain-English result | Status |
|---|---|---|---|
| **38a** | Do `r-` and `l-` sit in front of different letters inside the same Bath+Recipe pages? | **Dramatically yes:** `r-` sits before **vowels `a`/`o` (~76–81%)**; `l-` sits before **consonants `k`/`ch`/`sh` (~75–83%)**. | ✅ Confirmed |
| **39** | Is `-am` line-finality different in Currier A vs B? Are `-am…-am` chains repeated words? What are label `-am` words? | **Three clear answers:** (1) **Currier A puts `-am` mid-line ~46% of the time; Currier B puts it at line-ends ~80% (Bath 97.8%!)**, even at identical line lengths. (2) `-am…-am` chains are **94% distinct words** (`dam cham`, `chdam qokam`), not stuttering. (3) `-am` words on Pharma/Zodiac/Rosettes labels are longer and 57–90% `o/a`-initial. | ✅ Confirmed |
| **40** | Do any core findings break if we merge intra-word comma pen-lifts? | **No.** All five major locks hold identically across zero, conservative (587), and aggressive (972) comma merges. | ✅ Confirmed |
| **41 & 42** | Are `l-`/`r-` actually **`ol-/al-` and `or-/ar-` with the starting vowel dropped**? | **Major breakthrough.** Almost **100%** of core `l-`/`r-` words have attested `o-`/`a-` twins, AND `l-`/`r-` follow **`-y`/vowels ~77% of the time** vs **~29%** for the full `ol-/al-/or-/ar-` forms (**all 13 tested roots agree**, even inside the same section!). **56.4%** of multi-letter `l/r` words are cleanly restorable. | ✅ Confirmed |
| **43 & 51** | What are mid-line `-am` words doing in Currier A vs B? (And what's Bath's lone exception?) | Bath's only non-final `-am` is `f75r.44 otam olaiin`. Both A and B chain `-am…-am` and avoid `qo-` afterward; **only Currier A** avoids following `-am` with a measure word. | ✅ Confirmed |
| **44** | Are label `-am` words genuinely coined unique names? | Borderline—more diverse than Herbal/Bath prose, indistinguishable from Starred Recipes. Kept as a rendering convention only. | ⏸️ Borderline |
| **45, 48, 49, 56** | Do *other* letters (`k, t, d, p, ch, sh, s, ckh…`) also drop starting `o-`/`a-` after vowels? | **Graded, yes!** `t-`, `d-`, `p-`, and `ckh-` all drop `o-`/`a-` after vowels even strictly mid-line (`d-` does it on `daiin`, `dar`/`dal`, and `dy`). **`k-`** has the same inventory everywhere (35%), **but only follows the vowel rule in Herbal & Pharma** (not Bath/Starred/Astro—*not* a Currier A/B rule!). `ch-`/`sh-`/`s-` simply lack `o-` twins. | ✅ Confirmed |
| **46** | Which exact ending letters trigger `l-/r-` vowel drop? Does it cross line breaks? | A smooth **5-tier ladder:** **`o` (88%) > `y` (73%) >> `l/r` (32%) > `d/s` (23%) > `n/m` (12%)**. **Does NOT cross line breaks** (same hard boundary as syntax!). Couldn't tell whether `o` or `a` drops because ~90% of roots have both twins. | ✅ Confirmed |
| **50** | Which `-o` words trigger elision? | Mostly the **`-cheo/-cho` verb family** (100%); standalone `o` behaves differently (33%). Small sample (39 clear-space tokens). | ⚠️ Small sample |
| **52 & 55** | Is it a general "avoid two vowels touching" rule across the whole book? | Refined across two runs: words starting with **`a`/`o` *without* a bare twin avoid following vowels even more than words *with* a twin** (avoidance vs repair!). Overall, word starts split cleanly into low-`prev-V` (`{a, sh, i, e, ch, y, c, o}`: 10–38%) vs high-`prev-V` (`{d, s, f, k, t, p, l, q, r}`: 52–78%). | ✅ Split into 3 mechanisms in T65 |
| **54 & 58** | Does vowel drop depend on the previous word's *grammar role* (verb vs participle), or just its spelling? | **Purely spelling/sound!** Verbs (`-edy`: **71.9%**) and participles (`-ey`: **72.4%**) trigger elision identically. An apparent "`e`-count ladder" in T54 turned out to be section mix (zero-`e` endings like `-ky`/`-ly` also elide at 68–91%). | ✅ Confirmed |
| **57** | Does `VERB → qo-` happen only because verbs end in `-y`? | **NO — it is real syntax.** Consonant-final `-ed` verbs still pull `qo-` at **33.8%** (just like `-edy` at **35.1%**), while non-verb bare `-y` nouns sit at baseline (**17.8%**). `qo-` also *avoids* `-o` (10.8%), so it is **not** a hiatus repair. | ✅ Confirmed |
| **59c & 66** | Why are `och-` and `osh-` so often line-initial (~55–68%)? | Initially thought to be Herbal paragraph openers—**corrected in T66:** they are **body line-initial** words (not paragraph-first) and **mostly *outside* Herbal**. Mechanism still open. | ⚠️ Open |
| **60** | Do Currier B's 10 mid-line `-am → MEASURE` exceptions break the onset rule? | No—8 of 10 followers start with `o/a`, exactly as expected after consonant-final `-m`. | ✅ Confirmed |
| **61 & 67** | Do bare `X` and `oX` (`daiin`/`odaiin`, `dar`/`odar`, `kar`/`okar`, `lchedy`/`olchedy`, `raiin`/`oraiin`…) act like different words? | **No!** Across **15/15** pairs they share virtually identical **right-hand** neighbours, and across **13/15** pairs identical **left-hand** positions too (only `tar` vs `otar` differs: `tar` opens lines 41.5% vs 0.8%). Safe to collapse each pair to **one core gloss**. | ✅ Confirmed |
| **62 & 65** | Why did `ch-/sh-/c-` cluster with vowels in Task 55? | **Three separate mechanisms were mixed together:** (1) **`a-`/`y-`** (and `o-`-lean) avoid vowels for **sound/spelling** reasons (proven on the same roots); (2) **`q-`/`l-`/`d-`** are **syntactically chosen**; (3) **`ch-`/`sh-`/`c-`** simply follow measures, linkers, and closers rather than verbs. | ✅ Confirmed |
| **69a & 69b** | Do `ch-/sh-/c-` lock into a fixed phrase template? Is `l-` extra-strong after `-ed`? | **No to both.** After `ch-/sh-/c-`, ~50–60% of followers are measures/linkers *no matter what came before*. And "`l-` after `-ed`" was just **14 one-off pairs** (not established). | ✅ Confirmed |
| **73a** | Why did `d-` prefer bare-`y` nouns over verbs? | **`d-` averages two opposite families:** `daiin`/`dain`/`dar`/`dal` prefer following **bare-`y` nouns** (~13–17%), while **`dchedy`/`dshedy`** prefer following **`-edy` verbs** (~12.4%). | ✅ Confirmed |

---

## Phase 7: Big-Picture Checks & Translator Updates (Tasks 64, 68, 70a)

| Task | What we asked | Plain-English result | Status |
|---|---|---|---|
| **68a** | If we clean up commas, dropped vowels, and `o-`, does Voynich start looking statistically like English/Latin? | **No.** Removing 10% of word types barely nudges character predictability (`h2`: **2.12 → 2.14 bits**, vs English **~3.3–3.6**). The unusually repetitive, low-entropy texture is **built into the text itself**, not caused by spelling noise. | ✅ Confirmed |
| **68b** | Do similar-looking words cluster right next to each other (self-copying)? | Yes—adjacent words looked **2.2× more similar** within a line than across a line break (and adjacent lines are far more similar than shuffled lines from the same page), fading by lag 4. | ⚠️ Flagged for audit in T70a |
| **68c** | How much of the weird English in the translator comes from section guesses bleeding across sections? | **67%** of section-flavoured words fire in the *wrong* section (`"outer-arc cusp measure"` 93%, `"prepared stellar extract"` 90%, `"taurus sector"` 100%, `"completed root balm"` 100%, `"red alkanet"` 93%!). Also measured **12,198 bracketed slots** in the pre-`v3` text. | ✅ Confirmed |
| **64** | Clean HTML bugs & add a zero-guess reading mode. | Fixed `d` inside `chd/shd` printing `"take"`, added `ain`, duplicate-word sanitizer, and a new **`Skeleton`** dropdown mode (shows structure like `VERB / MEAS / LINK` without guessed nouns). *(One residual `,d:'take'` + section-bleed gating still pending in T73b/77.)* | ✅ Done (finish in T77) |
| **70a** | Re-run 68b using *interior* words only (removing line-start and line-end words). | Reported an even bigger **10.9×** lag-1 / **7.5×** lag-2 / **2.2×** lag-4 drop across line breaks—**BUT flagged for a bug audit** because cross-line lag-1 shouldn't have 236 interior pairs (minimum real distance is 3) and lag-4 cross-line dropped by half (`4.2% → 2.0%`). | ⏸️ **ON HOLD (bug audit needed)** |

---

## Still queued / not run yet (Tasks 74–77)
- **74a** *(was 70a audit)* — Print sample pairs and cleanly re-run the interior-only near-repeat test to verify whether line-scoped self-copying really is ~10× or a script bug.
- **74b** *(was 70b)* — Recompute character entropy (`h2`) after treating digraphs (`ch`, `sh`, `ee`, `ii`, `cth`, `ckh`…) as single symbols, for a fairer comparison to Latin/German/English.
- **75** *(was 71)* — Audit the old repo's existing image-linked claims (e.g., **Attack 207** Pharma same-page shelf-label echoes and **Attack 214** Bath cross-leaf callouts) against proper label-shuffle and line-order nulls.
- **76** *(was 72)* — Cross-check the five most transcription-sensitive locks against the other three transliterations (`RF1b-er`, `IT2a-n`, `GC2a-n v101`).
- **77** *(was 73b)* — Finish the two HTML cleanups (remove residual `,d:'take'` and gate the 9 bleeding section glosses behind `MODE` so section bleed drops from `67%` to `<10%`).