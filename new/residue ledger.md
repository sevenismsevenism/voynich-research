# Residue Ledger — chat-side T-series (T10–T181)

**Status:** supplementary ledger, NOT an attack write-up.
**Compiled:** 2026-12-30 UTC
**Provenance:** results produced in an assistant chat session against
`data/ZL3b-n.txt`, `data/RF1b-er.txt`, `data/IT2a-n.txt` using an ad-hoc parser,
then re-verified against `tools/voynich_corpus.py`.

---

## 0. Read this first — denominator warning

The chat session ran ~170 tasks on a **non-canonical parser**. Its token base was
35,075, later 35,057. The canonical module gives different counts. **Any number
below marked `[canonical]` was re-run through `voynich_corpus.py`; everything
else is on the old base and is not directly comparable to other attacks.**

Canonical baseline (verified 2026-12-30, `load_lines()` + `unit=='P'`,
`unit_sub!='t'`, non-empty):

| corpus | loci | P lines | words | clean_words | para_start | para_end | `paragraphs()` |
|---|---|---|---|---|---|---|---|
| ZL3b-n   | 5385 | 4120 | 35053 | 34758 (6977 types) | 740 | 740 | 742 |
| RF1b-er  | —    | 4120 | 34636 | — | **0** | **0** | **1** |
| IT2a-n   | —    | 4108 | 34469 | — | 772 | 763 | 772 |

Units ZL: `P 4130 · L 1029 · C 84 · R 142`.

Matches `attack238` header (4,120 / 742 / 35,053) exactly.
**Unreconciled:** `attack242` header quotes 34,780 clean words / 6,983 types;
this run gives 34,758 / 6,977 (Δ 22 tokens, 6 types). Filter difference not
identified. Do not treat the two as interchangeable until resolved.

### RF1b has no paragraph structure
`RF1b-er.txt` carries **zero** `<%>`/`<$>`. `voynich_corpus.paragraphs()` therefore
returns a **single 4,120-line block**. Every paragraph-level RF1b statistic is
**N/A, not null** — including anything that silently treats that block as one
paragraph. Use ZL + IT2a for paragraph tests; all three for line/token tests.

---

## 1. KEEP — re-verified on the canonical parser

| # | claim | canonical evidence |
|---|---|---|
| K1 | `-s` cannot fuse onto `-aiin/-ain/-iin` | MEAS hosts 5,252 tok → **1** fused (`daiins`) = **0.0190%**; other hosts 29,506 → 756 = **2.562%**. **135×** gap |
| K2 | `e`-base + `d` is a Currier-B marker | `che+d` A 3/611 = **0.5%**; `she+d` A 3/467 = **0.6%**; vs `che-` bare A 284/846 = 33.6%, `she-` bare 177/602 = 29.4%. **Herbal f1–25: 0 occurrences**; f26–57: 97 |
| K3 | `cXh` / `Xch` are positional allomorphs | line-initial share: `ckh` 1/179 (0.56%), `cth` 10/469 (2.13%), `cph` 4/119 (3.36%), `cfh` 1/32 (3.12%) vs `kch` 32/247 (12.96%), `tch` 119/258 (**46.1%**), `pch` 143/238 (**60.1%**), `fch` 12/61 (19.7%) |
| K4 | `p/f` ≠ ornate `k/t` (H1 refuted) | bare-initial `p/(p+f)` vs `k/(k+t)`: L1w1 **91.4% vs 31.0%**; body w1 **95.7% vs 10.5%**; L1w2+ 68.4% vs 63.6%; body w2+ 64.1% vs 66.6%. Divergence is slot-specific, not uniform |
| K5 | gallows licensing is per-glyph, not a stop-class ban | bare/buffered: `*kd` 9/715 = **0.013**, `*td` 15/482 = 0.031, **`*pd` 29/25 = 1.160**, `*fd` 2/5 = 0.400; `*ks` 206/47 = 4.38, `*ts` 167/21 = 7.95, `*kc` 973/78 = 12.47, `*tc` 916/42 = 21.81; `*kl` 32/318 = 0.101, `*tl` 11/273 = 0.040 |

## 2. KEEP — chat-harness only, NOT yet canonical

Treat as provisional. Re-run before citing.

- **Line-boundary reset (excess MI, matched N).** carry = cross-excess / within-excess:
  ZL 0.122, RF1b 0.201, IT2a 0.230. Pipeline calibrated: `CTRL_markov1` **1.095**,
  English re-wrapped to ZL line lengths **1.035**.
- **Reset is edge-local, not whole-line.** ZL carry by pair: `(last,first)` 0.036,
  `(last,2nd)` 0.095, `(last−1,first)` 0.195, **`(last−1,2nd)` 0.455**; IT2a 0.744.
  Skipping both edge tokens recovers more than within-line k=2/k=3.
- **`k/t` family clumping is within-paragraph and independent.** Survives
  type-dedup (ok 80%→80%, qok 95%→93% of folios p<0.05). Co-movement
  `r(ok_share, qok_share)` = +0.095 (p=0.178, ZL), +0.028 (p=0.694, IT2a) → **null**.
- **5 down-page drift survivors** (BH q<0.05 over 36 tests, folio-FE, 3,000
  within-folio perms): `S_B −edy`, `S_B +ey`, `B_B −edy`, `B_B −qo-`, `B_B +aiin/ain`.
  All survive dropping L1 / para-0 / Llast; all replicate in IT2a.
- **`r(mid,suf)` survives a stemmed-only slot-iid null:** ZL −0.168 (z=−22.1),
  RF1b −0.183, IT2a −0.230; collapsed-unit version *strengthens* it (−0.221 ZL).
- **Apicius control (Gutenberg #16439, cleaned to 17,865 tok) reproduces 0/5
  Voynich signatures:** lenCV 0.450 vs 0.366; lag1 lift **0.16** vs 2.61;
  r_stemmed −0.050 vs −0.140; carry 0.696 native / 0.918 re-wrapped; no c11<c22 inversion.
- **`[th]` is editorial:** 22/22 ZL-braced `{ith}`; 21/22 read `cth` in RF1b/IT2a.
- **`x` ≈ `r`** (cos 1.317), 22/22 Currier B, `x→r` merge shifts any locked stat by ≤2 tokens.

## 3. RETRACTED — do not cite

| claim | why it failed |
|---|---|
| Herbal B `ok/(ok+ot)` down-page gradient (R²=0.329, t=−4.36) | within-folio perm **p=0.134**; driven by `f66r`; vanishes without it (R²=0.065) |
| `f66r` as a register anomaly / misfiled Herbal page | rank **6/57** for paragraph k-share range, perm p=0.0222 ≈ `f83r` 0.0246; ablated features → Herbal B. `$I=T`, so folio-range section rules misfiled it |
| "Voynich has no line-boundary information drop" (carry 0.75) | plug-in + N bias; corrected to 0.12–0.23 |
| Cross-line "anti-adjacency" as grammar | exact repeats **enriched** 1.2–2.2×, Pharma same-stem 2.2×; MI deficit is long-tail concentration |
| `lag2 > lag1` as a corpus-universal signature | `H_A` flat (ZL/RF1b) or reversed (IT2a); driven by Bath/Pharma/Text-B |
| `A B A` cadence as *structural* | same-class lift **0.94–1.21** = chance in all 3 corpora; the 20–46× count ratio was an `OTHER` base-rate artifact |
| Global OCP account of `r/d/o` boundary deficits | each reduces to an independently established conditioning rule |
| Sub-stem phonotactic rigidity (T94/T99/T115) | type+atomized gap 0.16 bits; generator reproduces char h2 to 0.024 bits |
| `p/f` as ornate `k/t` (H1) | see K4 |
| Unified paragraph-level `k/t` state | co-movement null |
| Hand-3 vs Hand-5 `-aiin` as a spelling habit | spelling ratio reverses sign, p=0.55–0.70; hand ≡ quire inside Herbal B (H3 = quire Q only) |
| `EXT_NOTES_en` as a genre baseline | top tokens `f, r, v, pages, png, attack` — folio-ID/filename fragments, not prose |
| Herbal-B down-page liquid rise as global | `H_B` only (p=0.033), fails BH q<0.05; all other sections ns |
| "1,516 IT2a paragraph markers" | field-index bug (`ss` read as `para_start`); correct 772/763 |

## 4. Method rules adopted

1. Define sections from **`$I` + `$L` metadata**, never folio-number ranges.
   The range rule produced two false results (Herbal-B count 32 vs 25; `f66r`).
2. Use **within-folio** permutation nulls for any folio-FE statistic.
3. Match N before comparing mutual information across streams; report the
   column-marginal null, not raw MI.
4. Report both sign-test and signed-rank; sign-test alone would have falsely
   retracted the page-turn sawtooth.
5. Search the repo and the literature **before** running a new test.

## 5. Open

- Reconcile the 22-token / 6-type delta vs `attack242`'s clean-word count.
- Re-run §2 on the canonical parser.
- Blind image coding: **superseded** by `attack19` (pixel-derived traits, 110
  herbal folios) and `attack153` (permutation-tested classifier). A human-coding
  study at N=127 with m=8–12 has MDE **d≈0.64** — only large effects detectable.
  Spec + generator retained in `tools/residue_harness.py` for reference only.