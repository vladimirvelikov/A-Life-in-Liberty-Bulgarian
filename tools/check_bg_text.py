#!/usr/bin/env python3
"""Extra checks for a Bulgarian chapter: straight quotes, unaccented Стефан, [CHECK] markers, dash spacing."""
import re, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for name in sys.argv[1:]:
    t = open(os.path.join(ROOT, 'bg', name), encoding='utf-8').read()
    en = open(os.path.join(ROOT, 'en', name), encoding='utf-8').read()
    straight = [(i+1, l) for i, l in enumerate(t.splitlines()) if '"' in l or "'" in l]
    unacc = len(re.findall(r'Стефан(?!̀)', t))
    checks = re.findall(r'\[CHECK:[^\]]*\]', t)
    hyphen_dash = len(re.findall(r'\s-\s', t))
    print(name, 'words bg', len(t.split()), 'en', len(en.split()), 'straight-quote lines', len(straight), 'unaccented Стефан', unacc, 'CHECK', len(checks), 'spaced hyphen', hyphen_dash)
    for i, l in straight:
        print('   straight quote line', i, l[:160])
    for c in checks:
        print('   ', c)
