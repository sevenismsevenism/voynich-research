# Voynich Manuscript Research Project — Lay README

*Last updated: 2026-12-31 · Research audit: `PATCH v2.52` · Rule-based reader: `v4.3` (`v4.4` polish queued)*

This project combines two parallel tracks:
1. **Structural research** — testing what is actually true about how the Voynich text is built, using statistics and three independent transcriptions (plus comparisons against real Latin recipes).
2. **A rule-based HTML reader** — a mechanical translator ([voynich translator](https://htmlpreview.github.io/?https://github.com/sevenismsevenism/voynich-research/blob/4ce8a360c29176e7ff60a3ad850e5f20a51326f3/new/voynich_translator.html)) that turns those structural rules into readable English using placeholder meanings.

---

## The Honest Headline

| Layer | Status | Plain-English meaning |
|---|---|---|
| **Cleaning & transcription** | ~90–95% solved | Most copyist artifacts, torn letters, and weird punctuation marks are understood. |
| **Structure & layout patterns** | Mostly mapped | We know a great deal about word shapes, line breaks, paragraph behavior, and section differences—and we have checked them across independent copies. |
| **Real English meanings** | **0% verified** | Words in the reader like *infuse, wash, boil, oil, root, star,* and *essence* are **unverified working placeholders**, not proven translations. |

---

## What We're Measuring Against

- **Three Voynich transcriptions:** `ZL` (primary, ~35,057 main-text words), `RF1b` (~34,659 words — *note: has **no** paragraph markers, so paragraph tests don't apply to it*), and `IT2a` (~34,491 words, merges comma breaks). A fourth copy (`GC2a`) uses a different alphabet and isn't tested here.
- **One real-language baseline so far:** ***Apicius*** (classical Latin recipes) — both a partial Books I–V body-only copy (`6,317` words) and the full cleaned Project Gutenberg edition (`17,865` words).

---

## What We've Learned (Things That Actually Held Up)

### 1. How words are built
- **Nearly half the book is "stemless":** About **47%** of main-text words are just a prefix glued straight onto an ending with no middle chunk. In the remaining words, **150 common middles** cover over 80% of occurrences.
- **Position-swapping letter groups:** Forms like `cth / ckh / cph / cfh` behave the same as `tch / kch / pch / fch`, swapping depending on whether they sit at the start or inside a word.
- **Dedicated line/paragraph openers:** Words starting with bare `p` or `f` are **opening markers** for first lines of paragraphs (not fancy versions of `k` and `t`). `f` only shows up in Herbal A, Starred Recipes, and Pharma.
- **Currier A vs. B dialect split:** Whether `che-` / `she-` pairs with `d` separates the two main "dialects" about **93% of the time** (putting `f65v` in B and `f67r1–f70r2` in A).
- **The `-s` gap:** `-s` almost never attaches directly to `-aiin / -ain` endings (`135×` rarer than expected), which forces standalone `s` after measure-like words.
- **Commas are mid-word pen lifts:** `IT2a` (which removes commas) glues together ~29% of `ZL`'s comma splits, versus 0.5% of dot splits.
- **Unusually tight word lengths:** Voynich words stay closer to the same length (`CV ≈ 0.36`) than both random word-builders (`0.42`) and real Latin recipes (`0.43–0.45`). Even after removing stemless words *and* collapsing multi-letter symbols (`ch, sh, aiin, eedy, ee, ii`) into single units, **longer middles still pair with shorter endings**—driven heavily by words that carry no ending at all.

### 2. How Voynich differs sharply from real Latin recipes (*Apicius*)
- **Back-to-back word repeats:** Real Latin *avoids* repeating the same word immediately (`0.02–0.16×` chance). Voynich **repeats words right next to each other `2.61×` more often than chance** (`chol chol`, `qokeedy qokeedy`) — more than a 16× difference.
- **Line breaks actually interrupt the text:** Real Latin flows straight across line breaks with little drop. Voynich drops sharply between the end of one line and the start of the next (even inside the same paragraph), while its prefix-to-ending coupling is **modest** — only **1.3–1.7×** Latin's, not a crazy outlier.
- **Skip-one word echoes (`A B A`):** Bath, Pharma, and Text B repeat exact words two (and in Pharma, four) spaces apart (`daiin shey daiin`, `shedy qokedy shedy`) — **not** abstract grammar-class rhythms, just exact words echoing.

### 3. Paragraphs, pages, and sections
- **Two-scale structure:** Word-to-word links drop sharply at **line breaks**, yet **topic and ending style carry smoothly across paragraph breaks** (even after subtracting out vertical page position) and only fall apart between unrelated pages.
- **Gentle `k`-vs-`t` clumping within paragraphs:** `ok/ot` words, `qok/qot` words, and other `k/t` words all clump inside paragraphs—even when counting each distinct word only once—**but independently** (there is no single paragraph-wide `k/t` switch).
- **Real top-to-bottom page drifts (and page-top resets):** Five trends survived strict multiple-testing checks and replicated in `IT2a`:
  - **Starred Recipes:** `-edy` fades down the page while `-ey` rises (and both snap back at page tops).
  - **Bath:** `-edy` and `qo-` fade down the page while `-aiin/-ain` rises (`-edy` and `qo-` snap back at page tops).
- **Sections & booklets:** **Bath** is the most rigid and repetitive section; **Pharma** is the most varied and language-like. **Quire Q (`f93–f96`)** is a binding patchwork—its six Hand-3 "Herbal B" pages (`f94r–f95v2`) act much more like other Herbal B pages than like Starred Recipes or the Currier-A neighbors bound beside them.
- **Non-text chart:** Line `f57v.3` is a `4 × 17` display of individual symbols, not a recipe.

---

## False Alarms We Caught and Dropped

Being willing to retract weak claims has kept the project honest. Major ideas we tested and **withdrew**:

- ❌ *`ok-` words fade down the page in Herbal B* — turned out to be one quirky page (`f66r`), not a section trend.
- ❌ *`f66r` is a misfiled/rogue text type* — five other pages swing just as wildly on `ok/ot`, and its other traits match ordinary Herbal B.
- ❌ *"Voynich flows smoothly across line breaks with zero reset"* — caused by statistical counting bias; there *is* a real drop.
- ❌ *"Both line edges act as inert wrappers / secret bridge skipping over the edges"* — edge pairs keep 60–106% of normal within-line coupling, and the apparent bridge vanished once comparing inside the same page.
- ❌ *"The `A B A` echo is an abstract grammar-class rhythm"* — repeating classes sit right at random chance; only exact repeated words spike.
- ❌ *"One paragraph-level `k/t` dial flips `ok/ot` and `qok/qot` together"* — they don't move together.
- ❌ *"Hand 3 vs. Hand 5 `-aiin` gap is a minim-spelling habit"* — the spelling ratio (`-aiin` vs. `-ain`) reversed direction and wasn't significant; it's just word frequency, and Hand 3 only appears in Quire Q.
- ❌ *"Word-length balancing is just multi-letter EVA spelling"* — collapsing multi-letter symbols actually made it stronger.
- ❌ *"Voynich prefix-ending coupling is `3×` real language"* — fairly matched against Latin recipes, it's only `1.3–1.7×`.
- ❌ *"Herbal B down-page liquid rise & Pharma `-ey` rise"* — both failed strict multiple-testing correction.
- ❌ *"`EXT_NOTES_en` as an English control"* — turned out to contain page IDs and `.png` filenames, not prose (retired).
- ❌ *Earlier retired claims:* `oror` = Alkanet, Herbal→Pharma plant-name bridges, Zodiac 4-element patterns, `p/f` as ornate `k/t`, and global `CLOSER` drop across all sections.

---

## Status of the Rule-Based Reader (`voynich_translator_no_images.html`)

- **Currently at `v4.3`** (managed by a separate translator model), offering three modes: **Skeleton** (structure tags only), **Structural** (rules only), and **Fluent** (rules plus legacy repo phrasing).
- **Known `v4.4` polish fixes already identified** (not yet applied):
  - Fix dangling `"the pure"` → `"the pure core"` and bare `"measures"` → `"the measures"`.
  - Fix `saiin` / `sain` splitting (`"select one measure / portion"`), trailing `"once …"` pluralization (`"three measure once boiled"`), `"one measured doses"`, and `"the infused one infused measure"` (`f88r.19`).
  - Remove legacy phrase overrides that erase real repeated boil words (e.g., 5 boils on `f75r.38`), fix `f65r.1`'s silent dead match, and scope remaining stray jargon/cross-section leaks (`okol`, `ykchey rubric sectors`, `dental order`, `os teody`, `STEM.al` `"star"` outside Astro/Zodiac).
  - Fix minor grammar glitches (`"boil liquid liquids"`, `"four times thoroughly"`, `"Then heat it, then, with..."`, `"another liquids"`, `qsg` stray `[g]`), update the HTML `<details>` header from `v4.2` to `v4.4`, and recount remaining `[bracketed]` unknowns.

---

## What's Left To Do

### 1. Immediate Research Batch (`T182–T188` — Ready to Run)
1. **Reconcile the exact word count (`T182`):** Explain the difference between our harness (`35,057`), title-excluded (`35,035`), and `voynich_corpus.py` (`34,780`) down to the single token.
2. **Finish the line-edge puzzle (`T183`):** Check all four cross-line jumps (`c11, c12, c21, c22`) under the **same within-page shuffle** to see if `(last, first)` really is uniquely suppressed compared to `(last−1, 2nd)`.
3. **Add more real-language baselines from GitHub (`T184`):** Pull *Caesar* (Latin narrative) and *Cato* or *Celsus* (practical/medical Latin) from `cltk/lat_text_latin_library` (avoiding flaky Gutenberg), and measure prefix-to-ending coupling with the **exact same automatic rule** on every language.
4. **Decisive word-length test (`T185`):** Check whether middle-vs-ending length balancing survives strictly on words that have **both** a non-empty middle **and** a non-empty ending—and compare directly to Latin.
5. **Explain the `2.61×` back-to-back word repeats (`T186`):** Find out whether high-frequency "function" words or rare "content" words are repeating next to each other, compare across the 5 scribes and sections, and contrast with Latin's `0.16×` avoidance.
6. **Page-turn vs. open-spread check (`T187`):** Separate turning a leaf (`recto → verso`) from glancing across an open two-page spread (`verso → next recto`) to see what triggers the page-top resets.
7. **Consolidate the master ledger (`T188`):** Cross-check older repo analyses for repeats, zero-suffixes, and sawtooth resets, and publish one clean Locked / Retracted / Open summary.

### 2. Broader External & Cipher Comparisons
- Add **medieval recipe/herbal texts** (e.g., Middle English *Forme of Cury*, once a clean copy is fetched/dropped locally) **and constructed cipher/table/grille controls** to ask the killer benchmark question: *what real or artificial writing system reproduces **all** of Voynich's fingerprints at once* (`lenCV ≈ 0.36`, `lag1 ≈ 2.6×`, `carry ≈ 0.12–0.31`, and `r_stemmed ≈ −0.22`)?

### 3. Apply the `v4.4` Translator Polish
- Hand the `v4.4` fix list to the separate HTML translator model, regenerate `voynich_rule_based_translation.txt`, and record the final post-`v4.4` bracket counts.

### 4. Blind Image-to-Text Coding (The Only Way to Test Real Word Meanings)
- No amount of text-only statistics can verify what words *mean*. The blueprint is **locked and ready** (`T173` / `T181`):
  - **127** eligible Herbal pages across 4 dialect/handwriting blocks (`95 / 20 / 6 / 6`).
  - **10** preregistered primary drawing-trait × word-part tests (minimum detectable effect **`d ≈ 0.64`** — strong links detectable; subtle ones out of reach at this book size).
  - Canonical stdlib generator hash locked: `4e83ab4cfa26e60dac58900d6803312966c2462df66532838abf85cb8b7a06ed`.
- **Next human step:** Generate and save the blind key and blank scoring sheet **outside `/tmp`**, score the plant drawings *without looking at the text*, verify coder agreement (`κ ≥ 0.70` on a 20% re-score), and run the already-validated statistical checker (`T149`).
