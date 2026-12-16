"""Génère les 365 cartes « principe du jour », les contrôle et produit des planches de relecture.

python generer.py            -> sortie/cartes/001.png … 365.png (sans logo de pile), cartes.json,
                                sortie/planches/planche_01.png …, rapport des problèmes à l'écran
Le logo de pile est ajouté au moment de l'envoi (envoyer.py), d'après la pile réelle.
"""
from __future__ import annotations

import importlib
import json
import os
import sys
from itertools import zip_longest

from PIL import Image

import rendu
from rendu import EXEMPLES, F_PETIT, F_TEXTE, F_TITRE, F_GRAS, H, W, Carte, rendre, vers_rgb
from schemas import S

MODULES = ["c_physique", "c_chimie", "c_maths", "c_bio", "c_quantique_thermo", "c_univers", "c_info"]
CARTES_DIR = os.path.join(rendu.SORTIE, "cartes")
PLANCHES_DIR = os.path.join(rendu.SORTIE, "planches")


def _signature(police, ch):
    mk = police.getmask(ch)
    return (mk.size, bytes(mk))


_ND = {}


def _manque_glyphe(police, ch):
    if id(police) not in _ND:
        _ND[id(police)] = _signature(police, chr(0xF0000))
    return _signature(police, ch) == _ND[id(police)]


def controler(num, carte, img):
    pbs = []
    if img.info["bas_texte"] > H:
        pbs.append(f"texte trop long ({img.info['bas_texte'] - H} px de trop)")
    if img.info["fin_titre"] > W - 26:
        pbs.append(f"titre trop long ({int(img.info['fin_titre'] - (W - 26))} px)")
    import schemas
    textes = [(carte.texte.replace("*", ""), F_TEXTE), (carte.titre, F_TITRE)] + schemas.TEXTES_SCHEMA
    for txt, pol in textes:
        for ch in set(txt):
            if ord(ch) > 127 and ch != " " and _manque_glyphe(pol, ch):
                pbs.append(f"glyphe absent : {ch!r} (U+{ord(ch):04X})")
    import schemas as _s
    if _s.DEBORDS:
        pbs.append("texte du schéma hors zone : " + " | ".join(_s.DEBORDS))
    return pbs


def charger():
    exemples = [c for c, _ in EXEMPLES]
    par_module = []
    for m in MODULES:
        try:
            mod = importlib.import_module(m)
        except ModuleNotFoundError:
            print(f"(module {m} absent, ignoré)")
            continue
        par_module.append(list(mod.CARTES))
    # calendrier : les 5 cartes validées d'abord, puis chaque domaine réparti régulièrement sur l'année
    # (la k-ième carte d'un domaine de n cartes tombe à la position (k + 0,5)/n), sans deux domaines
    # identiques d'affilée quand c'est évitable.
    domaines = {}
    for c in (c for groupe in par_module for c in groupe):
        domaines.setdefault(c.domaine, []).append(c)
    cles = []
    for rang, (dom, liste) in enumerate(domaines.items()):
        for k, c in enumerate(liste):
            cles.append(((k + 0.5) / len(liste), rang, c))
    file = [c for _, _, c in sorted(cles, key=lambda t: (t[0], t[1]))]
    melange = []
    while file:
        i = next((j for j, c in enumerate(file[:6]) if not melange or c.domaine != melange[-1].domaine), 0)
        melange.append(file.pop(i))
    return exemples + melange


def planche(cartes_img, debut, echelle=2, cols=3):
    marge = 12
    lw, lh = W * echelle, H * echelle
    rows = (len(cartes_img) + cols - 1) // cols
    out = Image.new("RGB", (marge + cols * (lw + marge), marge + rows * (lh + marge + 14)), (52, 54, 58))
    from PIL import ImageDraw
    dd = ImageDraw.Draw(out)
    for i, img in enumerate(cartes_img):
        cx = marge + (i % cols) * (lw + marge)
        cy = marge + (i // cols) * (lh + marge + 14)
        out.paste(vers_rgb(img, echelle), (cx, cy + 14))
        dd.text((cx, cy), f"n° {debut + i}", font=F_GRAS, fill=(230, 230, 230))
    return out


def main():
    os.makedirs(CARTES_DIR, exist_ok=True)
    os.makedirs(PLANCHES_DIR, exist_ok=True)
    cartes = charger()
    titres = {}
    index, problemes, apercus = [], [], []
    for num, carte in enumerate(cartes, 1):
        import schemas
        schemas.TEXTES_SCHEMA.clear()
        schemas.DEBORDS.clear()
        try:
            img = rendre(carte, None)
            pbs = controler(num, carte, img)
        except Exception as e:  # schéma défectueux
            img, pbs = None, [f"erreur de schéma : {type(e).__name__}: {e}"]
        if carte.titre in titres:
            pbs.append(f"doublon du n° {titres[carte.titre]}")
        titres.setdefault(carte.titre, num)
        if pbs:
            problemes.append((num, carte.titre, pbs))
        if img is not None:
            img.save(os.path.join(CARTES_DIR, f"{num:03d}.png"))
            apercu = rendre(carte, 80)
            apercus.append(apercu)
        index.append({"n": num, "domaine": carte.domaine, "titre": carte.titre})
    with open(os.path.join(rendu.SORTIE, "cartes.json"), "w", encoding="utf-8") as fh:
        json.dump(index, fh, ensure_ascii=False, indent=1)
    for k in range(0, len(apercus), 12):
        planche(apercus[k:k + 12], k + 1).save(os.path.join(PLANCHES_DIR, f"planche_{k // 12 + 1:02d}.png"))
    print(f"{len(cartes)} cartes générées.")
    dom = {}
    for c in cartes:
        dom[c.domaine] = dom.get(c.domaine, 0) + 1
    print("Par domaine :", ", ".join(f"{k} {v}" for k, v in sorted(dom.items(), key=lambda kv: -kv[1])))
    if problemes:
        print(f"\n{len(problemes)} carte(s) à corriger :")
        for num, titre, pbs in problemes:
            print(f"  n° {num} « {titre} » : " + " ; ".join(pbs))
    else:
        print("Aucun problème détecté.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
