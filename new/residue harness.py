#!/usr/bin/env python3
"""Residue harness — re-runs the surviving chat-ledger claims on the CANONICAL parser.

Companion to notes/RESIDUE_LEDGER.md and notes/PRIOR_WORK_CROSSWALK.md.
Uses tools/voynich_corpus.py so counts are comparable with attack238/241/242.

    python3 tools/residue_harness.py                 # ZL, all checks
    python3 tools/residue_harness.py --json out.json

Only checks listed as KEEP in the ledger are implemented. Retracted claims are
deliberately absent. Paragraph-level checks skip RF1b (zero <%>/<$> markers).
"""
import argparse
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voynich_corpus import load_lines, load_folio_meta, paragraphs  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
CORPORA = [('ZL', 'ZL3b-n.txt'), ('RF1b', 'RF1b-er.txt'), ('IT2a', 'IT2a-n.txt')]

CH_BARE = ('chear', 'cheal', 'chey', 'cheol', 'cheor', 'cheey', 'cheeol', 'cheeor')
SH_BARE = ('shear', 'sheal', 'shey', 'sheol', 'sheor', 'sheey', 'sheeol', 'sheeor')
CH_D = ('chedaiin', 'chedain', 'chedar', 'chedal', 'chedy', 'chedol', 'chedor', 'chedam')
SH_D = ('shedaiin', 'shedain', 'shedar', 'shedal', 'shedy', 'shedol', 'shedor', 'shedom')
CFORM = ('ckh', 'cth', 'cph', 'cfh')
SFORM = ('kch', 'tch', 'pch', 'fch')
CLUSTERS = ('kd', 'td', 'pd', 'fd', 'ks', 'ts', 'kc', 'tc', 'kl', 'tl')


def running(lines):
    out = []
    for l in lines:
        if l.unit == 'P' and l.unit_sub != 't' and l.words:
            out.append(l)
    return out


def guard(lines, label):
    units = collections.Counter()
    for l in lines:
        units[l.unit] += 1
    assert set(units) >= {'P', 'L', 'C', 'R'}, (label, dict(units))
    p = running(lines)
    if label == 'ZL':
        assert 4000 < len(p) < 4300, (label, len(p))
    return units, p


def census(lines, p):
    ps = pe = 0
    nw = nc = 0
    for l in p:
        nw += len(l.words)
        nc += len(l.clean_words)
        if l.para_start:
            ps += 1
        if l.para_end:
            pe += 1
    return dict(loci=len(lines), p_lines=len(p), words=nw, clean_words=nc,
                para_start=ps, para_end=pe, paragraphs=len(paragraphs(lines)))


def check_meas_s(vocab, total):
    meas = other = fused_m = fused_o = 0
    types = []
    for w, c in vocab.items():
        if w.endswith(('aiin', 'ain')):
            meas += c
        if len(w) > 2 and w.endswith('s'):
            if w[:-1].endswith(('aiin', 'ain', 'iin')):
                fused_m += c
                types.append(w)
            else:
                fused_o += c
    other = total - meas
    rm = fused_m / max(1, meas)
    ro = fused_o / max(1, other)
    return dict(meas_tokens=meas, fused_on_meas=fused_m, meas_rate_pct=100 * rm,
                other_tokens=other, fused_on_other=fused_o, other_rate_pct=100 * ro,
                ratio=ro / rm if rm else None, fused_types=sorted(types))


def check_ed_dialect(p):
    g = collections.defaultdict(collections.Counter)
    ha = hb = 0
    for l in p:
        lang = l.lang
        m = re.match(r'^f(\d+)', l.folio)
        num = int(m.group(1)) if m else 999
        for w in l.clean_words:
            if w in CH_BARE:
                g['che_bare'][lang] += 1
            if w in SH_BARE:
                g['she_bare'][lang] += 1
            if w in CH_D:
                g['che_d'][lang] += 1
            if w in SH_D:
                g['she_d'][lang] += 1
            if (w in CH_D or w in SH_D) and num <= 57:
                if num <= 25:
                    ha += 1
                else:
                    hb += 1
    out = {}
    for k in sorted(g):
        c = g[k]
        n = c['A'] + c['B']
        out[k] = dict(n=n, A=c['A'], B=c['B'], A_pct=100.0 * c['A'] / max(1, n))
    out['herbal_f1_25_ed'] = ha
    out['herbal_f26_57_ed'] = hb
    return out


def check_allomorph(p):
    ini = collections.Counter()
    tot = collections.Counter()
    forms = CFORM + SFORM
    for l in p:
        ws = l.clean_words
        if not ws:
            continue
        for pre in forms:
            if ws[0].startswith(pre):
                ini[pre] += 1
        for w in ws:
            for pre in forms:
                if w.startswith(pre):
                    tot[pre] += 1
    out = {}
    for pre in forms:
        out[pre] = dict(line_initial=ini[pre], total=tot[pre],
                        line_initial_pct=100.0 * ini[pre] / max(1, tot[pre]))
    return out


def check_pf_kt(lines):
    slot = collections.defaultdict(collections.Counter)
    for par in paragraphs(lines):
        for j, l in enumerate(par):
            ws = l.clean_words
            for i, w in enumerate(ws):
                if len(w) < 2 or w[0] not in 'pfkt':
                    continue
                key = ('L1' if j == 0 else 'body') + ('_w1' if i == 0 else '_w2plus')
                slot[key][w[0]] += 1
    out = {}
    for k in sorted(slot):
        c = slot[k]
        pf = c['p'] + c['f']
        kt = c['k'] + c['t']
        out[k] = dict(p=c['p'], f=c['f'], k=c['k'], t=c['t'],
                      p_share_pct=100.0 * c['p'] / max(1, pf),
                      k_share_pct=100.0 * c['k'] / max(1, kt))
    return out


def check_clusters(vocab):
    out = {}
    for cl in CLUSTERS:
        bare = buf = 0
        for w, c in vocab.items():
            if cl in w:
                bare += c
            for v in 'eo':
                if cl[0] + v + cl[1] in w:
                    buf += c
        out[cl] = dict(bare=bare, buffered=buf, ratio=bare / max(1, buf))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--json', default=None)
    args = ap.parse_args()
    report = {}
    for label, fname in CORPORA:
        path = os.path.join(DATA, fname)
        if not os.path.exists(path):
            print('skip %s (missing %s)' % (label, path))
            continue
        lines = load_lines(path)
        units, p = guard(lines, label)
        cen = census(lines, p)
        print('\n=== %s ===' % label)
        print('  units %s' % dict(units))
        print('  ' + '  '.join('%s=%s' % (k, v) for k, v in sorted(cen.items())))
        entry = dict(units=dict(units), census=cen)
        if cen['para_start'] == 0:
            print('  WARNING: no paragraph markers -> paragraph tests N/A')
            entry['paragraph_tests'] = 'N/A'
        if label != 'ZL':
            report[label] = entry
            continue
        vocab = collections.Counter()
        total = 0
        for l in p:
            for w in l.clean_words:
                vocab[w] += 1
                total += 1
        entry['types'] = len(vocab)
        entry['meas_s'] = check_meas_s(vocab, total)
        entry['ed_dialect'] = check_ed_dialect(p)
        entry['allomorph'] = check_allomorph(p)
        entry['pf_kt'] = check_pf_kt(lines)
        entry['clusters'] = check_clusters(vocab)
        r = entry['meas_s']
        print('  K1 -s/MEAS: %d/%d=%.4f%% vs %d/%d=%.3f%%  ratio=%.0fx'
              % (r['fused_on_meas'], r['meas_tokens'], r['meas_rate_pct'],
                 r['fused_on_other'], r['other_tokens'], r['other_rate_pct'], r['ratio'] or 0))
        for k in ('che_bare', 'che_d', 'she_bare', 'she_d'):
            d = entry['ed_dialect'][k]
            print('  K2 %-9s n=%4d A=%4d B=%4d A%%=%.1f' % (k, d['n'], d['A'], d['B'], d['A_pct']))
        print('  K2 Herbal f1-25 e+d=%d ; f26-57=%d'
              % (entry['ed_dialect']['herbal_f1_25_ed'], entry['ed_dialect']['herbal_f26_57_ed']))
        for pre in CFORM + SFORM:
            d = entry['allomorph'][pre]
            print('  K3 %-4s line-initial %3d/%4d = %5.2f%%'
                  % (pre, d['line_initial'], d['total'], d['line_initial_pct']))
        for k in sorted(entry['pf_kt']):
            d = entry['pf_kt'][k]
            print('  K4 %-10s p/(p+f)=%5.1f%%  k/(k+t)=%5.1f%%'
                  % (k, d['p_share_pct'], d['k_share_pct']))
        for cl in CLUSTERS:
            d = entry['clusters'][cl]
            print('  K5 *%s bare=%4d buffered=%4d ratio=%.3f' % (cl, d['bare'], d['buffered'], d['ratio']))
        report[label] = entry
    if args.json:
        with open(args.json, 'w', encoding='utf-8') as fh:
            json.dump(report, fh, indent=2, sort_keys=True)
        print('\nwrote %s' % args.json)


if __name__ == '__main__':
    main()