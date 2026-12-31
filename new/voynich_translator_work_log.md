# How the Voynich translator got into shape

## What it is

A rule-based reader that turns each line of the manuscript into English-like sentences. It is deterministic: the same text always gives the same output. **It is not a verified translation.** No word meaning in it has been confirmed by any outside test.

| File | What it is |
|---|---|
| `voynich_translator.html` | The translator with page scans (the live artifact) |
| `voynich_translator_no_images.html` | The same translator without scans |
| `voynich_rule_based_translation.txt` | All 5,376 lines, folio by folio |

## How it reads a line now

1. **Text.** Takes the ZL transcription, treats drawing gaps as word breaks, keeps joined glyphs, and merges some uncertain comma spaces.
2. **Repairs.** Rejoins stray single letters and restores some sounds that seem to drop after `o` or `y`.
3. **Splitting.** Breaks each word into prefixes, stem and endings, and splits unfamiliar stems again.
4. **Glossing.** Gives each piece an English meaning from the source repo or from later rule specs. Some meanings depend on the page type.
5. **Sentences.** Puts verbs first, turns repeats into counts, moves places to the end and adds joining words such as "the", "and" and "with".

## Stages

1. **Reader page.** The uploaded explorer's passages in folio order, with scans, a hide-Voynich switch, page notes and plain-English stats.
2. **First translator.** Dictionary plus prefix and suffix rules, with a folio browser.
3. **Readability passes.** Removed placeholder labels that were posing as meanings, simplified wording and built full sentences.
4. **c-forms.** Changed several times as the analysis changed. They now read as "strained extract" or "heated extract" in Fluent mode.
5. **Spec versions v3 to v4.4.** Patches written with a second model: section-limited meanings, rejoined letters, counts and plurals, a Skeleton mode and many wording fixes.

## Mistakes found and fixed

- **The text was damaged.** My cleaning step glued words across drawing gaps and deleted joined glyphs. It affected 999 of 5,376 lines and created words such as `daiincthey` that don't exist.
- **Phrases were clipped.** "vs source bath" and "gin the divided" came from my extraction code.
- **The text file went stale.** Twice I said it was rebuilt when it had been made from an old copy of the code.
- **Images disappeared.** Dropping in a script built from the image-free page removed the display code, and I didn't check.
- **Rules silently broke.** One bug dropped earlier verbs from a line. Another stopped the sound restorations from running.

## Unknown letters

Counts of letters left in square brackets, from before the v3 spec to now:

| Letter | Before | Now |
|---|---|---|
| `t` | 4,261 | 10 |
| `k` | 1,747 | 6 |
| `d` | 2,036 | 188 |
| `r` | 1,522 | 536 |
| `h` | 238 | 102 |
| `n` | 242 | 7 |
| `q` | 201 | 30 |
| `c` | 140 | 119 |
| `g` | 151 | 0 |

4,471 of 5,376 lines now have no brackets. Much of the drop comes from **relabelling or silencing** letters, not from decoding them. A line without brackets is not necessarily readable or right.

## Limits

- **Fluent wording is shaky.** It comes from the explorer's passages, and only 4 of its 104 appear whole in ZL. Some are stitched together from labels.
- **Spec statistics are unchecked.** I applied them as rules and did not reproduce the tests behind them.
- **Earlier analyses need rerunning.** The c-form and `-y` tests used the damaged text.
- **Skeleton mode is untested.**
- **No real browser test.** I checked the pages with code only.

## Still to do

- Smooth the lines that still read awkwardly.
- The older reader page (`voynich_english.html`) has had none of these changes, and repeats at least one citation that looks wrong.
- The optional change of `tar` from "earth" to "root" has not been applied.
