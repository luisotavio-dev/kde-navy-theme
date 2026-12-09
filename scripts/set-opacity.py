#!/usr/bin/env python3
"""Ajusta a translucidez (0-1) dos fundos dos temas do Plasma Navy.

Uso: scripts/set-opacity.py <pasta-do-tema> [--panels 0.72] [--widgets 0.72] [--popups 0.8]

Só altera o preenchimento do fundo (valores entre 0 e 1 exclusivos) nos SVGs
translucent/; máscaras de blur (1) e dicas (0) ficam intactas.
"""
import argparse, re, pathlib
ap = argparse.ArgumentParser()
ap.add_argument('theme'); ap.add_argument('--panels', type=float, default=0.72)
ap.add_argument('--widgets', type=float, default=0.72); ap.add_argument('--popups', type=float, default=0.8)
a = ap.parse_args()
t = pathlib.Path(a.theme) / 'translucent'
for rel, op in [('widgets/panel-background.svg', a.panels), ('widgets/background.svg', a.widgets),
                ('dialogs/background.svg', a.popups)]:
    p = t / rel
    s = p.read_text()
    s, n = re.subn(r'fill-opacity="(0\.\d+)"', 'fill-opacity="%g"' % op, s)
    p.write_text(s); print(f'{p}: {n} elementos -> {op:g}')
