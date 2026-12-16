"""Rendu des cartes « principe du jour » pour l'étiquette Hanshow Stellar Pro-213R-N.

Écran : 250 × 122 pixels, 3 couleurs (blanc, noir, rouge).
Chaque carte = titre + domaine, schéma à gauche, texte à droite, logo de batterie en haut à droite.

Usage : python rendu.py            -> génère les cartes d'exemple et une planche d'aperçu dans sortie/
"""
from __future__ import annotations

import math
import os
import sys
from dataclasses import dataclass
from typing import Callable

from PIL import Image, ImageDraw, ImageFont

W, H = 250, 122
BLANC, NOIR, ROUGE = 0, 1, 2
PALETTE_ECRAN = [(236, 234, 224), (28, 28, 30), (184, 32, 36)]  # aspect e-ink pour l'aperçu

ICI = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(ICI, "sortie")


# ---------- polices (bitmap, sans anticrénelage) ----------
def _police(noms: list[str], taille: int) -> ImageFont.FreeTypeFont:
    dossiers = [os.path.join(ICI, "polices"), r"C:\Windows\Fonts", "/usr/share/fonts/truetype/dejavu"]
    for nom in noms:
        for d in dossiers:
            p = os.path.join(d, nom)
            if os.path.exists(p):
                return ImageFont.truetype(p, taille)
    raise FileNotFoundError(f"Aucune police parmi {noms}")


F_TEXTE = _police(["tahoma.ttf", "DejaVuSans.ttf"], 10)
F_TITRE = _police(["tahomabd.ttf", "DejaVuSans-Bold.ttf"], 11)
F_PETIT = _police(["tahoma.ttf", "DejaVuSans.ttf"], 9)
F_GRAS = _police(["tahomabd.ttf", "DejaVuSans-Bold.ttf"], 10)
F_GRAND = _police(["tahomabd.ttf", "DejaVuSans-Bold.ttf"], 15)


# ---------- π lisible ----------
# En bitmap 10 px, le π de Tahoma ressemble à un « n ». On le dessine avec Arial (ou DejaVu sous Linux),
# dont la barre déborde : tout appel à ImageDraw.text / textlength passe par ces deux enveloppes.
_PI = {}


def _police_pi(f):
    cle = (getattr(f, "path", ""), f.size)
    if cle not in _PI:
        gras = "bd" in os.path.basename(str(cle[0])).lower() or "bold" in str(cle[0]).lower()
        noms = ["arialbd.ttf", "DejaVuSans-Bold.ttf"] if gras else ["arial.ttf", "DejaVuSans.ttf"]
        try:
            _PI[cle] = _police(noms, f.size)
        except FileNotFoundError:
            _PI[cle] = f
    return _PI[cle]


_texte_orig = ImageDraw.ImageDraw.text
_longueur_orig = ImageDraw.ImageDraw.textlength


def _morceaux(texte, f):
    i = 0
    while i < len(texte):
        if texte[i] == "π":
            yield "π", _police_pi(f)
            i += 1
        else:
            j = texte.find("π", i)
            j = len(texte) if j < 0 else j
            yield texte[i:j], f
            i = j


def _texte(self, xy, text, fill=None, font=None, *a, **k):
    if not isinstance(text, str) or "π" not in text or not isinstance(font, ImageFont.FreeTypeFont) or k.get("anchor"):
        return _texte_orig(self, xy, text, fill, font, *a, **k)
    x, y = xy
    base = y + font.getmetrics()[0]
    for morceau, f in _morceaux(text, font):
        _texte_orig(self, (x, base), morceau, fill, f, *a, anchor="ls", **k)
        x += _longueur_orig(self, morceau, font=f)


def _longueur(self, text, font=None, *a, **k):
    if not isinstance(text, str) or "π" not in text or not isinstance(font, ImageFont.FreeTypeFont):
        return _longueur_orig(self, text, font, *a, **k)
    return sum(_longueur_orig(self, m, font=f) for m, f in _morceaux(text, font))


ImageDraw.ImageDraw.text = _texte
ImageDraw.ImageDraw.textlength = _longueur


def nouvelle_image() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("P", (W, H), BLANC)
    flat = []
    for c in PALETTE_ECRAN:
        flat.extend(c)
    img.putpalette(flat + [0] * (768 - len(flat)))
    d = ImageDraw.Draw(img)
    d.fontmode = "1"  # pas d'anticrénelage : un pixel est blanc, noir ou rouge
    return img, d


# ---------- éléments communs ----------
def batterie(d: ImageDraw.ImageDraw, x: int, y: int, pct: float) -> None:
    """Logo de pile 19×9 : contour noir, remplissage proportionnel, rouge sous 20 %."""
    d.rectangle([x, y, x + 16, y + 8], outline=NOIR)
    d.rectangle([x + 17, y + 2, x + 18, y + 6], fill=NOIR)
    largeur = round(13 * max(0.0, min(1.0, pct / 100)))
    if largeur > 0:
        d.rectangle([x + 2, y + 2, x + 1 + largeur, y + 6], fill=ROUGE if pct < 20 else NOIR)


def texte_riche(d, x, y, largeur, texte, police=F_TEXTE, interligne=11) -> int:
    """Texte justifié à gauche avec retour à la ligne ; les mots entre *astérisques* sont en rouge.
    Renvoie l'ordonnée sous la dernière ligne."""
    mots = []
    rouge = False
    # espaces insécables devant : ; ! ? pour ne jamais commencer une ligne par la ponctuation
    for sig in (" :", " ;", " !", " ?"):
        texte = texte.replace(sig, "\u00a0" + sig[1])
    import re as _re
    for brut in [m for m in texte.split(" ") if m]:
        debut = brut.startswith("*")
        fin = bool(_re.search(r"\*[.,;:!?)»\u00a0]*$", brut)) and (len(brut.strip(".,;:!?)»\u00a0")) > 1 or rouge)
        mot = brut.replace("*", "")
        if debut:
            rouge = True
        mots.append((mot, ROUGE if rouge else NOIR))
        if fin:
            rouge = False
    espace = d.textlength(" ", font=police)
    cx, cy = x, y
    for mot, couleur in mots:
        lm = d.textlength(mot, font=police)
        if cx > x and cx + lm > x + largeur:
            cx, cy = x, cy + interligne
        d.text((cx, cy), mot, font=police, fill=couleur)
        cx += lm + espace
    return cy + interligne


def fleche(d, x0, y0, x1, y1, couleur=NOIR, pointe=3):
    d.line([x0, y0, x1, y1], fill=couleur)
    a = math.atan2(y1 - y0, x1 - x0)
    for s in (+1, -1):
        d.line([x1, y1, x1 - pointe * math.cos(a + s * 0.6), y1 - pointe * math.sin(a + s * 0.6)], fill=couleur)


def courbe(d, pts, couleur=NOIR, epaisseur=1):
    d.line([tuple(map(round, p)) for p in pts], fill=couleur, width=epaisseur)


def tirets(d, x0, y, x1, couleur=NOIR, pas=3):
    for x in range(x0, x1, pas * 2):
        d.line([x, y, min(x + pas - 1, x1), y], fill=couleur)


# ---------- carte ----------
@dataclass
class Carte:
    domaine: str
    titre: str
    texte: str
    schema: Callable[[ImageDraw.ImageDraw, int, int, int, int], None]
    largeur_schema: int = 108


def rendre(carte: Carte, pct_batterie: float | None) -> Image.Image:
    img, d = nouvelle_image()
    # bandeau : domaine en rouge, titre en noir gras, pile à droite
    d.text((3, 2), carte.domaine.upper(), font=F_PETIT, fill=ROUGE)
    xd = 3 + d.textlength(carte.domaine.upper(), font=F_PETIT) + 5
    d.text((xd, 1), carte.titre, font=F_TITRE, fill=NOIR)
    if pct_batterie is not None:
        batterie(d, W - 22, 3, pct_batterie)
    d.line([3, 15, W - 4, 15], fill=NOIR)
    # schéma à gauche, texte à droite
    ls = carte.largeur_schema
    carte.schema(d, 2, 18, ls, H - 20)
    img.info["bas_texte"] = texte_riche(d, ls + 7, 19, W - ls - 10, carte.texte)
    img.info["fin_titre"] = xd + d.textlength(carte.titre, font=F_TITRE)
    return img


# ---------- schémas ----------
def schema_noether(d, x, y, w, h):
    lignes = [("temps", "E", "énergie"), ("espace", "p", "impulsion"), ("rotation", "L", "moment cin.")]
    pas = h // 3
    for i, (sym, q, nom) in enumerate(lignes):
        cy = y + pas * i + pas // 2 - 2
        cx = x + 12
        if sym == "temps":  # horloge
            d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], outline=NOIR)
            d.line([cx, cy, cx, cy - 6], fill=NOIR)
            d.line([cx, cy, cx + 4, cy + 2], fill=NOIR)
        elif sym == "espace":  # translation
            fleche(d, cx, cy, cx + 9, cy)
            fleche(d, cx, cy, cx - 9, cy)
            d.rectangle([cx - 2, cy - 5, cx + 2, cy - 2], fill=NOIR)
        else:  # rotation : arc fléché
            d.arc([cx - 8, cy - 8, cx + 8, cy + 8], 200, 520 - 40, fill=NOIR)
            fleche(d, cx + 6, cy - 6, cx + 8, cy - 1)
        d.text((cx - 10, cy + 9), sym, font=F_PETIT, fill=NOIR)
        fleche(d, x + 34, cy, x + 52, cy)
        d.text((x + 58, cy - 9), q, font=F_GRAND, fill=ROUGE)
        lw = d.textlength(nom, font=F_PETIT)
        d.text((x + 63 - lw / 2, cy + 9), nom, font=F_PETIT, fill=NOIR)


def schema_landauer(d, x, y, w, h):
    bx0, by0, bx1, by1 = x + 8, y + 6, x + w - 10, y + 52
    d.rectangle([bx0, by0, bx1, by1], outline=NOIR)
    mx = (bx0 + bx1) // 2
    d.line([mx, by0, mx, by0 + 16], fill=NOIR)
    d.line([mx, by1 - 16, mx, by1], fill=NOIR)
    d.line([mx, by0 + 17, mx + 7, by0 + 23], fill=ROUGE, width=2)  # porte entrouverte
    for (px, py) in [(-30, 12), (-18, 30), (-36, 38), (-12, 16), (16, 22), (30, 36), (24, 10)]:
        cx, cy = mx + px, by0 + py
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=NOIR)
    fleche(d, mx - 8, by0 + 28, mx + 6, by0 + 28, ROUGE)
    d.text((x + 6, by1 + 6), "1 bit effacé", font=F_PETIT, fill=NOIR)
    d.text((x + 6, by1 + 18), "Q ≥ kT·ln 2", font=F_GRAS, fill=ROUGE)
    # vagues de chaleur
    for k in range(3):
        bx = x + 80 + k * 7
        courbe(d, [(bx + 2 * math.sin(t / 2), by1 + 28 - t) for t in range(0, 14)], ROUGE)


def schema_fourier(d, x, y, w, h):
    x0, x1 = x + 4, x + w - 2
    cy, amp = y + 30, 20
    d.line([x0, cy, x1, cy], fill=NOIR)
    d.line([x0, y + 4, x0, y + 56], fill=NOIR)
    n = x1 - x0

    def carre(t):
        return 1 if math.sin(t) >= 0 else -1

    def somme(t, k):
        return sum(math.sin((2 * j + 1) * t) / (2 * j + 1) for j in range(k)) * 4 / math.pi

    per = 2 * math.pi * 2 / n  # deux périodes sur la largeur
    courbe(d, [(x0 + i, cy - amp * carre(i * per)) for i in range(n)], ROUGE)
    courbe(d, [(x0 + i, cy - amp * somme(i * per, 3)) for i in range(n)], NOIR)
    d.text((x + 4, y + 62), "créneau = Σ sinus", font=F_PETIT, fill=NOIR)
    d.text((x + 4, y + 74), "sin x + sin 3x/3", font=F_PETIT, fill=ROUGE)
    d.text((x + 4, y + 85), "  + sin 5x/5 + …", font=F_PETIT, fill=ROUGE)


def _profil(d, x, y, w, h, r, p, label):
    """Profil d'énergie : niveau des réactifs r, des produits p (0 = bas, 1 = haut)."""
    def niv(v):
        return y + h - 6 - v * (h - 22)
    xp = 0.36 if r > p else 0.64  # Hammond : sommet près de l'espèce la plus haute
    pts = []
    for i in range(w):
        t = i / (w - 1)
        u = min(1.0, max(0.0, (t - 0.18) / 0.64))
        s = u * u * (3 - 2 * u)
        bosse = 0.5 * math.exp(-((t - xp) / 0.11) ** 2)
        pts.append((x + i, niv(r + (p - r) * s + bosse)))
    d.text((x - 1, niv(r) + 1), "R", font=F_PETIT, fill=NOIR)
    d.text((x + w - 6, niv(p) + 1), "P", font=F_PETIT, fill=NOIR)
    courbe(d, pts, NOIR)
    sx, sy = min(pts, key=lambda q: q[1])
    d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=ROUGE)
    d.text((x + w // 2 - d.textlength(label, font=F_PETIT) / 2, y + h + 1), label, font=F_PETIT, fill=NOIR)


def schema_hammond(d, x, y, w, h):
    d.line([x + 2, y + 2, x + 2, y + h - 16], fill=NOIR)
    d.text((x + 4, y), "E", font=F_PETIT, fill=NOIR)
    _profil(d, x + 6, y + 10, 46, h - 34, 0.55, 0.0, "exo")
    for yy in range(y + 4, y + h - 18, 4):
        d.point((x + 56, yy), fill=NOIR)
    _profil(d, x + 60, y + 10, 46, h - 34, 0.0, 0.55, "endo")
    d.text((x + 6, y + h - 12), "● état de transition", font=F_PETIT, fill=ROUGE)


def schema_tunnel(d, x, y, w, h):
    base = y + 62
    e = base - 22  # niveau d'énergie de la particule
    b0, b1 = x + 46, x + 64
    d.line([x + 2, base, x + w - 2, base], fill=NOIR)
    d.rectangle([b0, base - 44, b1, base], outline=NOIR)
    for k in range(b0 + 3, b1, 4):  # hachures
        d.line([k, base - 44, k - 3, base - 41], fill=NOIR)
    tirets(d, x + 2, e, x + w - 2)
    k, a, A = 0.45, 0.065, 14
    courbe(d, [(t, e - A * math.cos(k * (t - b0))) for t in range(x + 2, b0 + 1)], NOIR)
    courbe(d, [(t, e - A * math.exp(-a * (t - b0))) for t in range(b0, b1 + 1)], ROUGE, 2)
    B = A * math.exp(-a * (b1 - b0))
    courbe(d, [(t, e - B * math.cos(k * (t - b1))) for t in range(b1, x + w - 1)], NOIR)
    d.text((x + 2, base + 4), "onde", font=F_PETIT, fill=NOIR)
    d.text((b0 - 6, base + 4), "barrière", font=F_PETIT, fill=NOIR)
    d.text((x + 2, base + 16), "dans la barrière : ψ ~ e^(−κx)", font=F_PETIT, fill=ROUGE)


# ---------- 5 cartes d'exemple ----------
EXEMPLES = [
    (Carte("Physique", "Théorème de Noether",
           "À chaque *symétrie continue* des lois de la physique correspond une *grandeur conservée.* "
           "Mêmes lois à tout instant : l'énergie se conserve ; en tout lieu : l'impulsion ; "
           "dans toute direction : le moment cinétique.",
           schema_noether), 85),
    (Carte("Thermo · info", "Principe de Landauer",
           "Effacer un bit d'information dissipe au moins *kT·ln 2* de chaleur. "
           "L'information est physique : c'est ce coût, payé par sa mémoire, qui empêche le "
           "*démon de Maxwell* de violer le second principe.",
           schema_landauer), 62),
    (Carte("Maths", "Série de Fourier",
           "Tout signal périodique est une *somme de sinusoïdes* de fréquences multiples. "
           "Même un créneau, aux angles vifs, s'obtient en empilant des sinus impairs "
           "de plus en plus fins : c'est la base du MP3 et de l'IRM.",
           schema_fourier), 40),
    (Carte("Chimie", "Postulat de Hammond",
           "L'état de transition *ressemble à l'espèce la plus proche en énergie.* "
           "Réaction exothermique : il est *précoce,* proche des réactifs. "
           "Endothermique : *tardif,* proche des produits.",
           schema_hammond), 15),
    (Carte("Quantique", "Effet tunnel",
           "Une particule peut traverser une barrière *plus haute que son énergie :* "
           "son onde décroît *exponentiellement* dedans sans s'annuler. "
           "D'où la radioactivité α et le microscope à effet tunnel.",
           schema_tunnel), 100),
]


def vers_rgb(img: Image.Image, echelle: int) -> Image.Image:
    return img.convert("RGB").resize((W * echelle, H * echelle), Image.NEAREST)


def planche(images: list[tuple[str, Image.Image]], echelle: int = 3) -> Image.Image:
    """Aperçu : chaque carte agrandie dans un boîtier d'étiquette."""
    from PIL import ImageDraw as D
    marge, bord, legende = 30, 26, 26
    cw, ch = W * echelle + 2 * bord, H * echelle + 2 * bord
    cols = 2
    rows = (len(images) + cols - 1) // cols
    out = Image.new("RGB", (marge + cols * (cw + marge), marge + rows * (ch + legende + marge)), (52, 54, 58))
    dd = D.Draw(out)
    fl = _police(["segoeuib.ttf", "DejaVuSans-Bold.ttf"], 18)
    for i, (nom, img) in enumerate(images):
        cx = marge + (i % cols) * (cw + marge)
        cy = marge + (i // cols) * (ch + legende + marge)
        dd.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=22, fill=(226, 228, 236))
        dd.rectangle([cx + bord - 3, cy + bord - 3, cx + cw - bord + 2, cy + ch - bord + 2], fill=(150, 150, 150))
        out.paste(vers_rgb(img, echelle), (cx + bord, cy + bord))
        dd.text((cx + 4, cy + ch + 4), nom, font=fl, fill=(235, 235, 235))
    return out


def main() -> None:
    os.makedirs(SORTIE, exist_ok=True)
    rendus = []
    for i, (carte, pct) in enumerate(EXEMPLES, 1):
        img = rendre(carte, pct)
        img.save(os.path.join(SORTIE, f"jour{i}_taille_reelle.png"))
        rendus.append((f"Jour {i} · {carte.titre}  (pile {pct} %)", img))
    planche(rendus).save(os.path.join(SORTIE, "apercu_5_jours.png"))
    print("Aperçu :", os.path.join(SORTIE, "apercu_5_jours.png"))


if __name__ == "__main__":
    sys.exit(main())
