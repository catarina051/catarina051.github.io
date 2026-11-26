"""Cria as instâncias estáticas das fontes variáveis usadas para converter texto em curvas.
uso: python3 preparar_fontes.py   (requer: pip install fonttools uharfbuzz)"""
import os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

AQUI = os.path.dirname(os.path.abspath(__file__))
ORIG = os.path.join(AQUI, "..", "03-tipografia", "fontes")
DEST = os.path.join(AQUI, "fontes-estaticas")
os.makedirs(DEST, exist_ok=True)
for fam, loc in [("Fraunces", {"wght": 800, "opsz": 144, "SOFT": 100, "WONK": 1}),
                 ("Fraunces", {"wght": 600, "opsz": 72, "SOFT": 100, "WONK": 0}),
                 ("DancingScript", {"wght": 700}), ("Caveat", {"wght": 700}),
                 ("Nunito", {"wght": 800}), ("Nunito", {"wght": 600}), ("Nunito", {"wght": 400})]:
    f = TTFont(os.path.join(ORIG, f"{fam}-Variable.ttf"))
    instancer.instantiateVariableFont(f, loc).save(os.path.join(DEST, f"{fam}-{loc['wght']}.ttf"))
print("fontes prontas em", DEST)
