"""Petits éléments de dessin pour les schémas des cartes (zone ~108 × 102 px, 3 couleurs).

Chaque carte décrit son schéma par une fonction  lambda s: (...)  qui appelle les méthodes de S.
Coordonnées relatives au coin haut-gauche de la zone du schéma. Couleurs : "k" noir, "r" rouge.
"""
from __future__ import annotations

import math

from rendu import (F_GRAND, F_GRAS, F_PETIT, F_TEXTE, NOIR, ROUGE, BLANC, fleche, tirets)

TEXTES_SCHEMA = []  # (texte, police) dessinés, pour le contrôle des glyphes
DEBORDS = []  # textes du schéma qui sortent de sa zone
COUL = {"k": NOIR, "r": ROUGE, "w": BLANC}
_MATH = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
_MATH["abs"] = abs
_MATH["sgn"] = lambda v: (v > 0) - (v < 0)
_MATH["min"] = min
_MATH["max"] = max


class S:
    def __init__(self, d, x, y, w, h):
        self.d, self.x, self.y, self.w, self.h = d, x, y, w, h

    def _verif(self, x, y, lw, txt):
        if x < -2 or x + lw > self.w + 3 or y < -3 or y + 10 > self.h + 2:
            DEBORDS.append(txt)

    # --- conversions ---
    def P(self, x, y):
        return (round(self.x + x), round(self.y + y))

    # --- primitives ---
    def l(self, x0, y0, x1, y1, c="k", e=1):
        self.d.line([self.P(x0, y0), self.P(x1, y1)], fill=COUL[c], width=e)

    def a(self, x0, y0, x1, y1, c="k", p=3):
        X0, Y0 = self.P(x0, y0)
        X1, Y1 = self.P(x1, y1)
        fleche(self.d, X0, Y0, X1, Y1, COUL[c], p)

    def aa(self, x0, y0, x1, y1, c="k"):
        """Double flèche (équilibre / distance)."""
        self.a(x0, y0, x1, y1, c)
        self.a(x1, y1, x0, y0, c)

    def eq(self, x0, y, x1, c="k"):
        """Flèches d'équilibre ⇌."""
        self.a(x0, y - 1, x1, y - 1, c)
        self.a(x1, y + 2, x0, y + 2, c)

    def r(self, x0, y0, x1, y1, c="k", f=None):
        self.d.rectangle([self.P(x0, y0), self.P(x1, y1)], outline=COUL[c], fill=COUL[f] if f else None)

    def c(self, cx, cy, ra, c="k", f=None):
        X, Y = self.P(cx, cy)
        self.d.ellipse([X - ra, Y - ra, X + ra, Y + ra], outline=COUL[c], fill=COUL[f] if f else None)

    def el(self, cx, cy, rx, ry, c="k", f=None):
        X, Y = self.P(cx, cy)
        self.d.ellipse([X - rx, Y - ry, X + rx, Y + ry], outline=COUL[c], fill=COUL[f] if f else None)

    def pt(self, cx, cy, c="k", ra=2):
        self.c(cx, cy, ra, c, c)

    def arc(self, cx, cy, ra, a0, a1, c="k"):
        X, Y = self.P(cx, cy)
        self.d.arc([X - ra, Y - ra, X + ra, Y + ra], a0, a1, fill=COUL[c])

    def p(self, pts, c="k", e=1, ferme=False, f=None):
        P = [self.P(*q) for q in pts]
        if f:
            self.d.polygon(P, fill=COUL[f], outline=COUL[c])
        elif ferme:
            self.d.line(P + [P[0]], fill=COUL[c], width=e)
        else:
            self.d.line(P, fill=COUL[c], width=e)

    def tt(self, x0, y0, x1, y1, c="k"):
        """Tirets."""
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) // 3))
        for i in range(0, n, 2):
            t0, t1 = i / n, min(1, (i + 1) / n)
            self.l(x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0, x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1, c)

    def t(self, x, y, txt, c="k", f="s"):
        """Texte ; f : s petit, n normal, b gras, g grand."""
        police = {"s": F_PETIT, "n": F_TEXTE, "b": F_GRAS, "g": F_GRAND}[f]
        TEXTES_SCHEMA.append((txt, police))
        self._verif(x, y, self.d.textlength(txt, font=police), txt)
        self.d.text(self.P(x, y), txt, font=police, fill=COUL[c])

    def tc(self, y, txt, c="k", f="s", cx=None):
        """Texte centré horizontalement (sur cx, par défaut le centre de la zone)."""
        police = {"s": F_PETIT, "n": F_TEXTE, "b": F_GRAS, "g": F_GRAND}[f]
        TEXTES_SCHEMA.append((txt, police))
        lw = self.d.textlength(txt, font=police)
        cx = self.w / 2 if cx is None else cx
        self._verif(cx - lw / 2, y, lw, txt)
        self.d.text((round(self.x + cx - lw / 2), round(self.y + y)), txt, font=police, fill=COUL[c])

    # --- éléments composés ---
    def f(self, expr, x0, x1, y0, y1, bx=4, by=4, bw=100, bh=60, c="k", e=1):
        """Trace expr(x) pour x dans [x0, x1], y dans [y0, y1], dans le cadre (bx, by, bw, bh)."""
        pts = []
        n = int(bw)
        for i in range(n + 1):
            xv = x0 + (x1 - x0) * i / n
            try:
                yv = eval(expr, {"__builtins__": {}}, dict(_MATH, x=xv))
            except (ValueError, ZeroDivisionError, OverflowError):
                if len(pts) > 1:
                    self.p(pts, c, e)
                pts = []
                continue
            if yv is None or not math.isfinite(yv):
                pts = []
                continue
            yv = max(y0 - (y1 - y0) * 0.05, min(y1 + (y1 - y0) * 0.05, yv))
            pts.append((bx + bw * i / n, by + bh - (yv - y0) / (y1 - y0) * bh))
        if len(pts) > 1:
            self.p(pts, c, e)

    def axes(self, bx=4, by=4, bw=100, bh=60, xl="", yl="", ox=None, oy=None):
        """Axes : origine en bas à gauche par défaut (ox, oy = position de l'axe en px dans le cadre)."""
        X0 = bx if ox is None else bx + ox
        Y0 = by + bh if oy is None else by + oy
        self.a(bx, Y0, bx + bw + 2, Y0)
        self.a(X0, by + bh, X0, by - 2)
        if xl:
            self.t(bx + bw - 3 - self.d.textlength(xl, font=F_PETIT), Y0 + 1, xl)
        if yl:
            self.t(X0 + 3, by - 4, yl)

    def g(self, courbes, x0, x1, y0, y1, xl="", yl="", bx=6, by=6, bw=96, bh=58, ox=None, oy=None):
        """Graphe complet : axes + liste de (expr, couleur)."""
        self.axes(bx, by, bw, bh, xl, yl, ox, oy)
        for item in courbes:
            expr, c = (item, "k") if isinstance(item, str) else item
            self.f(expr, x0, x1, y0, y1, bx, by, bw, bh, c)

    def fo(self, y, txt, c="r"):
        """Formule mise en valeur (gras centré)."""
        self.tc(y, txt, c, "b")

    def box(self, x, y, w, h, txt, c="k", tc="k"):
        TEXTES_SCHEMA.append((txt, F_PETIT))
        self.r(x, y, x + w, y + h, c)
        lw = self.d.textlength(txt, font=F_PETIT)
        self.d.text((round(self.x + x + w / 2 - lw / 2), round(self.y + y + h / 2 - 6)), txt, font=F_PETIT, fill=COUL[tc])

    def chaine(self, labels, y=30, h=14, c=None):
        """Boîtes reliées par des flèches, réparties sur la largeur ; c : liste de couleurs."""
        n = len(labels)
        gap = 8
        larg = [self.d.textlength(t, font=F_PETIT) + 6 for t in labels]
        tot = sum(larg) + gap * (n - 1)
        x = (self.w - tot) / 2
        for i, (t, lw) in enumerate(zip(labels, larg)):
            col = (c[i] if c else "k")
            self.box(x, y, lw, h, t, col, col)
            if i < n - 1:
                self.a(x + lw + 1, y + h / 2, x + lw + gap - 1, y + h / 2)
            x += lw + gap

    def pile(self, labels, x=None, y=4, h=13, gap=7, c=None):
        """Boîtes empilées verticalement avec flèches vers le bas."""
        for i, t in enumerate(labels):
            lw = self.d.textlength(t, font=F_PETIT) + 8
            xx = (self.w - lw) / 2 if x is None else x
            col = c[i] if c else "k"
            self.box(xx, y + i * (h + gap), lw, h, t, col, col)
            if i < len(labels) - 1:
                cx = (self.w / 2 if x is None else x + lw / 2)
                self.a(cx, y + i * (h + gap) + h + 1, cx, y + (i + 1) * (h + gap) - 1)

    def cycle(self, labels, cx=54, cy=42, R=30, c=None):
        """Étiquettes disposées en cercle avec flèches courbes entre elles."""
        n = len(labels)
        for i, t in enumerate(labels):
            ang = -math.pi / 2 + 2 * math.pi * i / n
            col = c[i] if c else "k"
            self.tc(cy + R * math.sin(ang) - 5, t, col, "s", cx + R * math.cos(ang) * 1.25)
            a1 = ang + 2 * math.pi / n * 0.3
            a2 = ang + 2 * math.pi / n * 0.7
            self.a(cx + R * math.cos(a1) * 0.8, cy + R * math.sin(a1) * 0.8,
                   cx + R * math.cos(a2) * 0.8, cy + R * math.sin(a2) * 0.8)

    def at(self, x, y, sym, c="k", ra=6):
        """Atome : cercle et symbole."""
        TEXTES_SCHEMA.append((sym, F_PETIT))
        self.c(x, y, ra, c, "w")
        lw = self.d.textlength(sym, font=F_PETIT)
        self.d.text((round(self.x + x - lw / 2 + 0.5), round(self.y + y - 6)), sym, font=F_PETIT, fill=COUL[c])

    def li(self, x0, y0, x1, y1, n=1, c="k"):
        """Liaison simple / double / triple entre deux points (raccourcie aux extrémités)."""
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy) or 1
        ux, uy = dx / L, dy / L
        nx, ny = -uy, ux
        a0x, a0y, a1x, a1y = x0 + ux * 6, y0 + uy * 6, x1 - ux * 6, y1 - uy * 6
        offs = {1: [0], 2: [-1.5, 1.5], 3: [-2.5, 0, 2.5]}[n]
        for o in offs:
            self.l(a0x + nx * o, a0y + ny * o, a1x + nx * o, a1y + ny * o, c)

    def niveaux(self, niv, x0=20, x1=70, y0=8, y1=70, labels=None, c="k"):
        """Niveaux d'énergie ; niv : valeurs 0..1 (bas..haut)."""
        for i, v in enumerate(niv):
            yy = y1 - v * (y1 - y0)
            self.l(x0, yy, x1, yy, c)
            if labels:
                self.t(x1 + 3, yy - 6, labels[i])

    def yv(self, v, y0=8, y1=70):
        return y1 - v * (y1 - y0)

    def barres(self, vals, bx=8, by=6, bw=92, bh=56, c=None, base=True):
        n = len(vals)
        vm = max(vals) or 1
        lw = bw / n
        for i, v in enumerate(vals):
            hh = v / vm * bh
            col = c[i] if c else "k"
            self.r(bx + i * lw + 1, by + bh - hh, bx + (i + 1) * lw - 1, by + bh, col, col)
        if base:
            self.l(bx, by + bh, bx + bw, by + bh)

    def onde(self, x0, x1, y, amp, lam, c="k", phase=0.0, e=1):
        pts = [(xx, y - amp * math.sin(2 * math.pi * (xx - x0) / lam + phase)) for xx in range(int(x0), int(x1) + 1)]
        self.p(pts, c, e)

    def ressort(self, x0, y, x1, n=6, amp=4, c="k"):
        pts = [(x0, y)]
        for i in range(1, 2 * n):
            pts.append((x0 + (x1 - x0) * i / (2 * n), y + (amp if i % 2 else -amp)))
        pts.append((x1, y))
        self.p(pts, c)

    def hex(self, cx, cy, R=12, c="k", rond=False):
        """Cycle benzénique (hexagone) ; rond=True dessine le cercle aromatique."""
        pts = [(cx + R * math.cos(math.pi / 6 + k * math.pi / 3), cy + R * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]
        self.p(pts, c, ferme=True)
        if rond:
            self.c(cx, cy, int(R * 0.55), c)

    def grille(self, x0, y0, nx, ny, pas, c="k"):
        for i in range(nx + 1):
            self.l(x0 + i * pas, y0, x0 + i * pas, y0 + ny * pas, c)
        for j in range(ny + 1):
            self.l(x0, y0 + j * pas, x0 + nx * pas, y0 + j * pas, c)

    def vec(self, x0, y0, dx, dy, c="k", lab=None):
        self.a(x0, y0, x0 + dx, y0 + dy, c)
        if lab:
            self.t(x0 + dx + 2, y0 + dy - 6, lab, c)


def C(domaine, titre, texte, fn, largeur=108):
    """Fabrique une carte dont le schéma est décrit par  lambda s: ...  (méthodes de S)."""
    from rendu import Carte
    return Carte(domaine, titre, texte, lambda d, x, y, w, h: fn(S(d, x, y, w, h)), largeur)
