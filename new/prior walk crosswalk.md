# Prior-work crosswalk — chat T-series vs existing attacks

**Compiled:** 2026-12-30 UTC
**Purpose:** the chat session numbered its tasks T1–T181 in a *parallel* scheme
that collided with this repo's attack numbering (attacks 1–243 all present).
This table records overlap so nothing is re-presented as new.

**Verification limit:** filenames were enumerated for all 1,128 blobs, but only
the executive summaries of attacks 42/98/166/238/239/241/242 and the JSON schemas
of 19/34/153/173 were read. Rows marked *apparently absent* are **unverified** —
they mean "not found in what was read", not "novel".

| chat task | existing work | status |
|---|---|---|
| T99/T100/T158 separators, sandhi, prev-char | **attack241** `WITHIN_LINE_SANDHI_AND_SPACES` — `.` vs `,`, 3×3 slot matrix, `<->` reset | **already covered** |
| T146/T147a/T152/T160/T166 line reset, carry, edge geometry | **attack238** `LINE_BREAK_BEHAVIOUR` — within-line ΔMI **+0.2036, z=+45.45**; cross-line **−0.0012**; controls paragraph edges, intrusions, Currier×section | **already covered**; chat reached the same answer three patches later and weaker |
| T83/T87/T140a/T153/T161/T169 lag repeats, paragraph cohesion | **attack239** `SELF_CITATION_AUTOCOPY_TEST` — Timm & Schinner autocopy, 4 falsifiable predictions, 34,780 tok / 207 folios, two orthographies | **already covered** |
| T153/T161/T169 lag decay d=1..6 | **attack241** T2 `lags` — stratum + within-line nulls, retention d2/d1 | **already covered** |
| T115/T126/T136/T143/T154/T162/T170/T178 slot entropy, word length, cluster bans | **attack242** `INTRA_WORD_SLOT_GRAMMAR` — slot automaton, DAG unidirectionality, word-length binomiality, 3-slot core, Currier stem shift | **substantial overlap** |
| T166 line-end compression | **attack42** `INTRALINE_SLOT_PROGRESSION_AND_MARGIN_COMPRESSION` — line-end 5.258 vs interior 5.331, **z=−3.77**; final-line `Q_ACT` 0.099 vs L1 0.148 | **already covered** |
| T155/T164/T171 down-page drift | **attack166** `VERTICAL_PAGE_ZONE_AND_RIGHT_TITLES` — Herbal 128 folios, top25%→bottom25% gallows .1005→.0794, final-y .3987→.3295, final-ol/or .1835→**.2083** | **partial** — attack166 is Herbal zones; chat's Bath/Starred quartile FE + BH matrix is a different cut |
| T159/T172 hand vs section, minim habits | **attack98** `FIVE_SCRIBE_IDIOLECT_AND_INVARIANCE_MATRIX` — `ii_double_minim` H1 85.1 / H2 62.9 / H3 65.4 / H4 87.6; `ee_geminate`; `edy_share_of_dy` | **already covered**; chat's H3/H5 `-aiin` claim retracted against it |
| T149/T156/T165/T173 blind image coding | **attack19** `HERBAL_VISUAL_PIGMENT_RADICAL_CONCORDANCE` — 110 folios (85 A / 25 B), pixel traits (`top_red_blossom_pct`, `mid_green_leaf_pct`, …) joined to opener gallows; **attack153** anatomy+pigment classifier, lift 1.7134 vs null 0.9994±0.1926, **z=3.71, p=0.001** | **superseded** — objective pixel measurement removes the κ gate entirely |
| T180 Quire Q coherence | **attack34** `SMALL_PLANT_QUIRE_P_Q_BRIDGE` — `LATE_HERBAL_B` = exactly f94r–f95v2, n=6, 484 tok, rare-shared 0.0903 vs early 0.0910; **attack173** — quire Q = f93r–f96v, hands 1+3, langs A+B; same-quire/diff-quire Jaccard ratio **1.18, z=18.45** | **partial** — spelling-ratio-by-hand cut not found in what was read |
| T147/T150/T151 misfiled folios, `f66r` | **attack173** quire architecture; **attack121** sheet-position law; **attack77** bifolio spread continuity | **partial** — `$I=T` vs `$I=H` misfiling not found in what was read |
| T126/T136 entropy vs English | Zandbergen, voynich.nu/extra/sol_ent.html — conditional h2 ZL-EVA **1.836** vs Latin 3.234 / Italian 3.126; **ZL-Cuva 2.124**, EVA described as a *verbose cipher* of Cuva | **already published (2024)** — chat's "atomization dissolves the gap" is a replication |
| Currier-partitioned conditional entropy | Lindemann et al. 2020, arXiv:2010.14697 | **already published** |
| T141 `-s` cannot fuse onto MEAS | not found in what was read | *apparently absent* — **unverified** |
| T144/T149b `che+d`/`she+d` Currier-B marker | not found in what was read | *apparently absent* — **unverified** |
| T155/T163 `cXh`/`Xch` line-initial allomorphy | attack242 covers positional allograph splitting | **likely covered** — check before claiming |
| T157 `p/f` vs `k/t` frame/slot divergence | not found in what was read | *apparently absent* — **unverified** |
| T143 `*kd/*td` vs `*pd` licensing | attack242 DAG/transition matrix likely covers | **likely covered** |
| T174 Apicius external control | repo `data/` holds only the 4 transcriptions; attack241 ships `caesar_bg_la` *metrics*, not text | **new corpus**, fetched fresh |

### External resources located (not yet ingested)
- `thevoynich.org/research-plants` — 364 root crops / 137 source views; 2,427
  screened images; 132 selected occurrences (52 Voynich / 44 Trinity / 36 other).
- HuggingFace `Gambarian/corpus-voynichianum` — annotated bibliography corpus.
- Zenodo record 18288894 — full-manuscript Excel dataset v2.0.
- `LaineyLouiseWard/voynich-glyph-embeddings` — DINOv3 palaeography, 7,096 letters.
- `discovervoynich.com/credits` advertises "two independent ratings of 222 plant
  details" — **Cloudflare-gated, unverified.** Do not cite as established.

### Numbering
Adopt repo attack numbering for new work. The T-series is retained only as a
historical index into the chat ledger.