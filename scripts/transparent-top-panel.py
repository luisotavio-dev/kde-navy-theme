#!/usr/bin/env python3
"""Deixa só a barra superior sem fundo no SVG do tema (reserva).

Normalmente quem tira o fundo, a sombra e o blur da barra é a cópia local do
Panel.qml gerada por bin/navy-desktop-override (marca a barra como NoBackground).
Estes elementos "north-*" transparentes valem se essa cópia não existir: a barra
continua sem fundo, mas com o blur do KWin.

O Plasma desenha o fundo de um painel procurando primeiro os elementos com o
prefixo da borda da tela ("north-" para um painel no topo) e só depois os
elementos sem prefixo. Este script cria os elementos "north-*" transparentes em
widgets/panel-background.svg e translucent/widgets/panel-background.svg; a dock
(embaixo) continua usando os elementos normais.

Uso: transparent-top-panel.py <pasta do tema do Plasma> [--undo]
"""
import re
import sys
from pathlib import Path

FRAME = ["topleft", "top", "topright", "left", "center", "right",
         "bottomleft", "bottom", "bottomright"]
HINTS = [f"hint-{s}-margin" for s in ("top", "bottom", "left", "right")]
MARK = "<!-- navy: north (barra superior transparente) -->"


def set_bottom_shadow(t: str, hidden: bool) -> str:
    for name in ("shadow-bottom", "shadow-bottomleft", "shadow-bottomright"):
        t = re.sub(r'(<[^>]*\bid="' + name + r'"[^>]*?)(/?>)',
                   lambda mm: re.sub(r'\sopacity="0"', "", mm.group(1))
                   + (' opacity="0"' if hidden else "") + mm.group(2), t, count=1)
    return t


def patch(svg: Path, undo: bool):
    t = set_bottom_shadow(svg.read_text(), hidden=False)
    t = re.sub(re.escape(MARK) + r".*?" + re.escape(MARK.replace("<!--", "<!--/")), "", t, flags=re.S)
    if not undo:
        out = []
        for name in FRAME + HINTS:
            m = re.search(r'<(rect|path)\b[^>]*\bid="' + re.escape(name) + r'"[^>]*/>', t)
            if not m:
                sys.exit(f"{svg}: elemento '{name}' não encontrado")
            el = m.group(0).replace(f'id="{name}"', f'id="north-{name}"')
            el = re.sub(r'fill-opacity="[^"]*"', 'fill-opacity="0"', el)
            if name.startswith("hint-"):  # margens da barra superior: 4px, independentes da dock
                el = re.sub(r'width="[^"]*"', 'width="4"', el)
                el = re.sub(r'height="[^"]*"', 'height="4"', el)
            if "fill-opacity" not in el:
                el = el.replace("/>", ' fill-opacity="0" />')
            out.append("  " + el)
        block = MARK + "\n" + "\n".join(out) + "\n" + MARK.replace("<!--", "<!--/") + "\n"
        t = t.replace("</svg>", block + "</svg>")
    svg.write_text(t)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    theme, undo = Path(sys.argv[1]), "--undo" in sys.argv
    for rel in ("widgets/panel-background.svg", "translucent/widgets/panel-background.svg"):
        if (theme / rel).exists():
            patch(theme / rel, undo)
            print(("removido de " if undo else "aplicado em ") + str(theme / rel))
