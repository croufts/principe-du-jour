"""Cartes : mathématiques (50) et probabilités-statistiques (25)."""
import math

from schemas import C


def koch(s, x0, y0, x1, y1, n, c="k"):
    if n == 0:
        s.l(x0, y0, x1, y1, c)
        return
    dx, dy = (x1 - x0) / 3, (y1 - y0) / 3
    ax, ay = x0 + dx, y0 + dy
    bx, by = x0 + 2 * dx, y0 + 2 * dy
    px = ax + dx * 0.5 + dy * math.sqrt(3) / 2
    py = ay + dy * 0.5 - dx * math.sqrt(3) / 2
    for a, b, c2, d in ((x0, y0, ax, ay), (ax, ay, px, py), (px, py, bx, by), (bx, by, x1, y1)):
        koch(s, a, b, c2, d, n - 1, c)


def mandel(s, bx, by, bw, bh):
    for i in range(bw):
        for j in range(bh):
            c = complex(-2.1 + 2.7 * i / bw, -1.2 + 2.4 * j / bh)
            z = 0
            for k in range(30):
                z = z * z + c
                if abs(z) > 2:
                    break
            if abs(z) <= 2:
                s.d.point(s.P(bx + i, by + j), fill=1)
            elif k in (3, 4):
                s.d.point(s.P(bx + i, by + j), fill=2)


def penrose_like(s):
    for k in range(5):
        a = 2 * math.pi * k / 5 - math.pi / 2
        b = a + 2 * math.pi / 5
        s.p([(54, 42), (54 + 34 * math.cos(a), 42 + 34 * math.sin(a)), (54 + 20 * math.cos(a + math.pi / 5), 42 + 20 * math.sin(a + math.pi / 5)),
             (54 + 34 * math.cos(b), 42 + 34 * math.sin(b))], "r" if k % 2 else "k", ferme=True)


CARTES = [
# ------------------------------------------------------------------ MATHS
C("Maths", "Identité d'Euler",
  "*e^(iπ) + 1 = 0* relie les cinq constantes fondamentales. Elle vient de e^(iθ) = cos θ + i sin θ : "
  "multiplier par e^(iθ) fait tourner d'un angle θ dans le plan complexe.",
  lambda s: (s.c(54, 40, 30), s.l(14, 40, 94, 40), s.l(54, 4, 54, 76), s.a(54, 40, 75, 19, "r"), s.arc(54, 40, 12, 315, 360, "r"),
             s.pt(24, 40, "r", 3), s.t(2, 44, "−1", "r"), s.t(86, 44, "1"), s.fo(82, "e^(iπ) = −1"))),

C("Maths", "Théorème fondamental",
  "Dériver et intégrer sont des *opérations inverses* : l'aire sous la courbe de f entre a et x a pour dérivée f(x). "
  "Calculer une aire revient à trouver une primitive.",
  lambda s: (s.axes(6, 4, 96, 58), s.p([(30, 62)] + [(30 + i, 62 - (20 + 14 * math.sin(i / 12))) for i in range(0, 50)] + [(79, 62)], "r", f="r"),
             s.f("20+14*sin((x-24)/12)", 0, 96, 0, 58, 6, 4, 96, 58), s.fo(76, "d/dx ∫f = f"))),

C("Maths", "Série de Taylor",
  "Une fonction régulière s'approche près d'un point par un *polynôme* construit sur ses dérivées. "
  "Plus on ajoute de termes, plus l'approximation s'étend : sin x ≈ x − x³/6.",
  lambda s: (s.g(["sin(x)", ("x", "r"), ("x-x**3/6", "r")], -3.5, 3.5, -1.6, 1.6, "", "", ox=48, oy=29), s.tc(70, "x, puis x − x³/6", "r"))),

C("Maths", "Le nombre e",
  "Placer 1 € à 100 % d'intérêt composé de plus en plus souvent ne donne pas une fortune infinie mais *e ≈ 2,718 €.* "
  "C'est la seule fonction exponentielle égale à sa dérivée.",
  lambda s: (s.g([("(1+1/x)**x", "r")], 1, 40, 1.8, 2.8, "n", ""), s.tt(6, 13, 102, 13), s.t(80, 16, "e"), s.fo(80, "(1 + 1/n)ⁿ → e"))),

C("Maths", "Argument diagonal de Cantor",
  "Les réels ne peuvent pas être numérotés : toute liste en oublie un, construit en changeant le n-ième chiffre du n-ième nombre. "
  "Il existe des *infinis plus grands* que d'autres.",
  lambda s: ([s.t(4, 4 + 12 * i, "0,") for i in range(5)],
             [s.t(14 + 7 * j, 4 + 12 * i, ch, "r" if i == j else "k", "b" if i == j else "s") for i, n in enumerate(("3141", "2718", "5772", "1414", "6180")) for j, ch in enumerate(n)],
             s.t(54, 30, "→ 0,4885…", "r"), s.t(54, 42, "absent !", "r"))),

C("Maths", "Théorèmes de Gödel",
  "Tout système d'axiomes assez riche pour l'arithmétique contient des énoncés *vrais mais indémontrables*, "
  "et ne peut prouver sa propre cohérence.",
  lambda s: (s.c(54, 40, 32), s.t(36, 22, "vrais"), s.c(54, 46, 16, "r"), s.t(40, 40, "prouvés", "r"), s.pt(78, 30, "r", 3), s.t(60, 76, "vrai mais"),
             s.t(44, 86, "indémontrable", "r"))),

C("Maths", "Hôtel de Hilbert",
  "Un hôtel infini complet peut toujours accueillir un client de plus : chacun passe de la chambre n à *n + 1.* "
  "Avec l'infini, une partie peut être aussi grande que le tout.",
  lambda s: ([s.box(4 + 20 * i, 10, 18, 16, str(i + 1)) for i in range(5)], [s.a(13 + 20 * i, 28, 30 + 20 * i, 40, "r") for i in range(4)],
             [s.box(24 + 20 * i, 42, 18, 16, str(i + 1)) for i in range(4)], s.box(4, 42, 18, 16, "+1", "r", "r"), s.t(4, 66, "n → n + 1"))),

C("Maths", "Infinité des nombres premiers",
  "Euclide : multipliez tous les premiers connus et ajoutez 1 ; le résultat n'est divisible par aucun d'eux, "
  "donc un *autre premier existe.* La liste ne finit jamais.",
  lambda s: (s.t(4, 8, "2 · 3 · 5 · 7 + 1", "k", "n"), s.t(20, 24, "= 211", "r", "n"), s.t(4, 46, "2 3 5 7 11 13 17"), s.t(4, 58, "19 23 29 31 …", "r"))),

C("Maths", "Raréfaction des premiers",
  "Les premiers se raréfient de façon régulière : jusqu'à x, il y en a environ *x / ln x.* "
  "Près d'un milliard, un nombre sur 21 est premier.",
  lambda s: (s.g([("x/log(x)", "r")], 2, 100, 0, 30, "x", "π(x)"), [s.pt(6 + 96 * (p - 2) / 98, 64 - 58 * k / 30, "k", 1) for k, p in enumerate((2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97), 1)],
             s.fo(80, "π(x) ~ x / ln x"))),

C("Maths", "Hypothèse de Riemann",
  "Tous les zéros non triviaux de la fonction zêta auraient une *partie réelle égale à 1/2.* "
  "Non démontrée depuis 1859, elle contrôle la répartition fine des nombres premiers.",
  lambda s: (s.axes(6, 4, 96, 70, "Re", "Im", ox=20, oy=70), s.l(62, 4, 62, 74, "r"), [s.pt(62, 70 - (z - 10) * 1.4, "r", 1) for z in (14.1, 21.0, 25.0, 30.4, 32.9, 37.6, 40.9, 43.3, 48.0, 49.8, 52.9)],
             s.t(52, 78, "1/2", "r"))),

C("Maths", "Théorème des quatre couleurs",
  "Quatre couleurs suffisent pour colorier toute carte sans que deux pays voisins partagent une couleur. "
  "Démontré en 1976 : *la première grande preuve par ordinateur.*",
  lambda s: (s.r(4, 4, 104, 76), s.l(40, 4, 40, 76), s.l(4, 40, 104, 40), s.l(72, 40, 72, 76), s.c(56, 40, 16, "r", "r"),
             s.t(4, 82, "4 suffisent toujours"))),

C("Maths", "Relation d'Euler des polyèdres",
  "Pour tout polyèdre convexe, *sommets − arêtes + faces = 2.* Cube : 8 − 12 + 6. "
  "Ce nombre invariant ouvre la topologie.",
  lambda s: (s.r(14, 26, 54, 66), s.r(34, 10, 74, 50), [s.l(a, b, a + 20, b - 16) for a, b in ((14, 26), (54, 26), (14, 66), (54, 66))],
             s.fo(76, "S − A + F = 2"))),

C("Maths", "Ruban de Möbius",
  "En recollant une bande avec une demi-torsion, on obtient une surface à *une seule face et un seul bord.* "
  "Une fourmi qui la parcourt revient sur l'autre « côté » sans franchir de bord.",
  lambda s: (s.f("16*sin(x)", 0, 6.28, -30, 30, 4, 10, 100, 50), s.f("-16*sin(x)+6*cos(x)", 0, 6.28, -30, 30, 4, 10, 100, 50, "r"),
             s.el(54, 35, 50, 22), s.t(4, 72, "1 face, 1 bord", "r"))),

C("Maths", "Théorème de la boule chevelue",
  "On ne peut pas peigner une sphère chevelue sans créer un épi : tout champ de vecteurs tangent continu *s'annule quelque part.* "
  "Il y a toujours un point sans vent sur Terre.",
  lambda s: (s.c(54, 40, 30), [s.a(54 + 22 * math.cos(a), 40 + 22 * math.sin(a), 54 + 22 * math.cos(a) - 8 * math.sin(a), 40 + 22 * math.sin(a) + 8 * math.cos(a)) for a in [k * 0.7 for k in range(9)]],
             s.pt(54, 14, "r", 3), s.t(62, 2, "épi", "r"))),

C("Maths", "Point fixe de Brouwer",
  "Toute application continue d'un disque dans lui-même laisse *au moins un point immobile.* "
  "Remuez un café sans éclabousser : une molécule finit à sa place de départ.",
  lambda s: (s.c(54, 40, 32), [s.a(54 + r * math.cos(a), 40 + r * math.sin(a), 54 + r * math.cos(a + 0.5) * 0.8, 40 + r * math.sin(a + 0.5) * 0.8) for r in (14, 26) for a in [k * 1.05 for k in range(6)]],
             s.pt(54, 40, "r", 3), s.t(60, 76, "point fixe", "r"))),

C("Maths", "Dimension fractale",
  "Le flocon de Koch a un périmètre infini qui enclôt une aire finie. Sa dimension vaut *log 4 / log 3 ≈ 1,26* : "
  "entre une ligne et une surface.",
  lambda s: (koch(s, 10, 60, 98, 60, 3, "r"), s.fo(72, "D = log 4 / log 3"))),

C("Maths", "Ensemble de Mandelbrot",
  "Les points c pour lesquels la suite z → z² + c reste bornée forment une figure d'une *complexité infinie* "
  "à toutes les échelles, née d'une règle d'une ligne.",
  lambda s: (mandel(s, 6, 2, 96, 74), s.fo(80, "z → z² + c"))),

C("Maths", "Nombre d'or",
  "Le rapport de deux termes successifs de Fibonacci tend vers *φ = (1 + √5)/2 ≈ 1,618*, solution de φ² = φ + 1. "
  "On le retrouve dans les spirales de tournesol.",
  lambda s: (s.r(4, 4, 64, 64), s.r(64, 4, 101, 41), s.r(64, 41, 101, 64), s.arc(64, 64, 60, 180, 270, "r"), s.arc(64, 41, 37, 270, 360, "r"),
             s.fo(76, "φ = (1 + √5)/2"))),

C("Maths", "Irrationalité de √2",
  "Si √2 = p/q irréductible, alors p² = 2q² : p est pair, donc q aussi, contradiction. La diagonale d'un carré "
  "est *incommensurable* à son côté : les Pythagoriciens en furent bouleversés.",
  lambda s: (s.r(20, 10, 70, 60), s.l(20, 60, 70, 10, "r", 2), s.t(36, 62, "1"), s.t(46, 26, "√2", "r", "b"), s.t(4, 74, "pas de fraction p/q"))),

C("Maths", "Transcendance de π",
  "π n'est racine d'aucun polynôme à coefficients entiers (Lindemann, 1882). Conséquence : la *quadrature du cercle* "
  "à la règle et au compas est impossible.",
  lambda s: (s.c(30, 34, 22), s.r(64, 14, 102, 52, "r"), s.t(54, 28, "≠"), s.tc(70, "même aire ?"), s.tc(82, "impossible", "r"))),

C("Maths", "Théorie des groupes",
  "Un groupe décrit les *symétries* d'un objet : on peut les composer, les inverser, et l'identité ne change rien. "
  "Cristaux, particules et Rubik's cube obéissent aux mêmes règles.",
  lambda s: (s.p([(54, 6), (90, 66), (18, 66)], ferme=True), s.tt(54, 6, 54, 70, "r"), s.arc(54, 46, 12, 200, 340, "r"), s.a(64, 40, 66, 44, "r"),
             s.t(4, 74, "6 symétries : D₃"))),

C("Maths", "Théorie de Galois",
  "Il n'existe pas de formule avec des racines pour résoudre toutes les équations de *degré 5 ou plus* : "
  "leur groupe de symétries n'est pas « résoluble ». Galois avait 20 ans.",
  lambda s: (s.t(4, 6, "degré 2 : formule ✓".replace("✓", "oui")), s.t(4, 20, "degré 3, 4 : oui"), s.t(4, 34, "degré 5 : non", "r", "b"),
             s.fo(60, "x⁵ − x − 1 = 0"))),

C("Maths", "Dernier théorème de Fermat",
  "aⁿ + bⁿ = cⁿ n'a *aucune solution entière* pour n ≥ 3. Énoncé en 1637 dans une marge trop petite, "
  "démontré par Andrew Wiles en 1994.",
  lambda s: (s.fo(8, "3² + 4² = 5²"), s.fo(30, "aⁿ + bⁿ ≠ cⁿ"), s.tc(44, "pour n ≥ 3", "r"), s.tc(66, "1637 → 1994"))),

C("Maths", "Ponts de Königsberg",
  "Un chemin passant une fois par chaque arête existe seulement si *0 ou 2 sommets ont un degré impair.* "
  "Euler l'a prouvé en 1736 : naissance de la théorie des graphes.",
  lambda s: ([s.pt(x, y, "r" , 4) for x, y in ((20, 40), (54, 10), (54, 70), (90, 40))], s.l(20, 40, 54, 10), s.l(20, 40, 54, 70), s.l(20, 40, 90, 40),
             s.l(54, 10, 90, 40), s.l(54, 70, 90, 40), s.arc(37, 25, 8, 0, 360), s.arc(37, 55, 8, 0, 360), s.t(4, 80, "4 degrés impairs"))),

C("Maths", "Valeurs propres",
  "Une transformation linéaire a des directions privilégiées que la matrice se contente d'*étirer* : Av = λv. "
  "Vibrations, Google PageRank et orbitales quantiques en découlent.",
  lambda s: (s.axes(6, 4, 96, 70, "", "", ox=48, oy=40), s.a(54, 44, 74, 24), s.a(54, 44, 88, 10, "r"), s.a(54, 44, 66, 56), s.a(54, 44, 60, 50, "r"),
             s.fo(82, "A·v = λ·v"))),

C("Maths", "Le déterminant",
  "Le déterminant d'une matrice est le *facteur par lequel elle multiplie les aires* (ou volumes). "
  "Nul : elle écrase l'espace et n'est pas inversible.",
  lambda s: (s.r(8, 40, 32, 64), s.p([(54, 64), (94, 54), (104, 24), (64, 34)], "r", ferme=True), s.a(36, 52, 50, 52),
             s.t(4, 70, "aire 1"), s.t(60, 70, "aire = |det|", "r"))),

C("Maths", "Complexes et rotations",
  "Multiplier par un nombre complexe, c'est *tourner et dilater* dans le plan. Multiplier par i fait tourner de 90° : "
  "i² = −1 revient à faire demi-tour.",
  lambda s: (s.axes(6, 4, 96, 70, "", "", ox=48, oy=40), s.a(54, 44, 84, 44), s.a(54, 44, 54, 14, "r"), s.a(54, 44, 24, 44), s.arc(54, 44, 14, 180, 360, "r"),
             s.t(86, 46, "1"), s.t(58, 8, "i", "r"), s.t(14, 46, "−1"))),

C("Maths", "Méthode de Newton",
  "Pour trouver une racine, on suit la *tangente* jusqu'à l'axe et on recommence : le nombre de chiffres exacts double "
  "à chaque étape. Votre calculatrice l'utilise pour √.",
  lambda s: (s.g(["0.08*x*x-1"], 0, 8, -1.5, 4, "", "", oy=40), s.l(94, 6, 70, 46, "r"), s.tt(70, 46, 70, 34), s.l(70, 34, 54, 46, "r"),
             s.pt(46, 46, "k", 2), s.t(36, 50, "racine"))),

C("Maths", "Croissance logistique",
  "Une population croît d'abord exponentiellement puis *sature* à la capacité du milieu : dN/dt = rN(1 − N/K). "
  "Courbe en S des épidémies, des bactéries et des innovations.",
  lambda s: (s.g([("1/(1+exp(-1.5*(x-4)))", "r")], 0, 8, 0, 1.2, "t", "N"), s.p([(6 + 96 * x / 8, 64 - 58 * math.exp(1.5 * (x - 4)) * 0.12 / 1.2) for x in [k * 0.25 for k in range(23)]]), s.tt(6, 16, 102, 16), s.t(84, 18, "K"))),

C("Maths", "Valeurs intermédiaires",
  "Une fonction continue qui passe d'une valeur négative à une valeur positive *s'annule forcément* entre les deux. "
  "Sur l'équateur, deux points opposés ont la même température.",
  lambda s: (s.g([("0.4*x*x*x-x-0.5", "r")], -1.5, 2.5, -2.5, 3, "", "", oy=33), s.pt(8, 60), s.pt(100, 8), s.pt(72, 39, "r", 3), s.t(66, 46, "0", "r"))),

C("Maths", "Série harmonique",
  "1 + 1/2 + 1/3 + 1/4 + … *diverge* : la somme dépasse toute valeur, mais avec une lenteur extrême "
  "(il faut 12 367 termes pour dépasser 10). Elle croît comme ln n.",
  lambda s: (s.g([("log(x)+0.577", "r")], 1, 100, 0, 5.5, "n", "Σ1/k"), s.tc(76, "≈ ln n + 0,577"))),

C("Maths", "Paradoxe de Zénon",
  "Achille doit d'abord parcourir la moitié du chemin, puis la moitié du reste… une infinité d'étapes. "
  "Pourtant 1/2 + 1/4 + 1/8 + … *= 1* : une somme infinie peut être finie.",
  lambda s: (s.r(4, 20, 100, 40), s.l(52, 20, 52, 40), s.l(76, 20, 76, 40), s.l(88, 20, 88, 40), s.l(94, 20, 94, 40), s.t(22, 24, "1/2"),
             s.t(56, 24, "1/4"), s.r(4, 20, 52, 40, "r"), s.fo(62, "Σ 1/2ⁿ = 1"))),

C("Maths", "Paradoxe de Banach-Tarski",
  "Avec l'axiome du choix, on peut découper une boule en 5 morceaux et les réassembler en *deux boules identiques* "
  "à l'originale. Les morceaux n'ont pas de volume définissable.",
  lambda s: (s.c(22, 36, 16), s.a(42, 36, 58, 36, "r"), s.c(74, 22, 12, "r"), s.c(86, 52, 12, "r"), s.tc(76, "1 → 2 (non mesurables)"))),

C("Maths", "Gauss-Bonnet",
  "L'intégrale de la courbure d'une surface fermée ne dépend que de son *nombre de trous* : ∫K dA = 2π(2 − 2g). "
  "La géométrie locale révèle la forme globale.",
  lambda s: (s.c(26, 36, 18), s.el(80, 36, 24, 14, "r"), s.el(80, 36, 8, 4, "r"), s.t(18, 60, "g = 0"), s.t(72, 60, "g = 1", "r"),
             s.fo(76, "∫K dA = 2πχ"))),

C("Maths", "Géométries non euclidiennes",
  "Sur une sphère, la somme des angles d'un triangle *dépasse 180°* ; sur une selle, elle est inférieure. "
  "Le postulat des parallèles n'est pas une vérité obligatoire.",
  lambda s: (s.c(30, 36, 24), s.p([(30, 12), (14, 46), (46, 46)], "r", ferme=True), s.t(10, 64, "> 180°", "r"),
             s.f("8*cosh((x-80)/14)-4", 60, 100, 0, 30, 60, 20, 40, 30), s.t(64, 64, "< 180°"))),

C("Maths", "Topologie",
  "Pour un topologue, une tasse et un beignet sont *la même chose* : on passe de l'un à l'autre par déformation "
  "continue, sans couper ni coller. Seul compte le nombre de trous.",
  lambda s: (s.r(10, 24, 40, 58), s.arc(48, 40, 10, 270, 450), s.t(20, 62, "tasse"), s.t(46, 36, "="), s.el(82, 40, 20, 12, "r"), s.el(82, 40, 6, 3, "r"),
             s.t(72, 62, "tore", "r"))),

C("Maths", "Multiplicateurs de Lagrange",
  "Pour optimiser f sous une contrainte g = 0, on cherche où leurs *gradients sont parallèles* : grad f = λ·grad g. "
  "Le point optimal est là où une ligne de niveau touche la contrainte.",
  lambda s: ([s.c(34, 52, r) for r in (10, 20, 30)], s.l(30, 6, 90, 66, "r"), s.pt(55, 31, "r", 3), s.a(55, 31, 64, 22), s.fo(80, "grad f = λ·grad g"))),

C("Maths", "Produit de convolution",
  "La convolution fait *glisser* une fonction sur une autre en sommant leurs produits. Flou d'une photo, écho d'une salle, "
  "réseaux de neurones : tout filtre linéaire en est une.",
  lambda s: (s.f("1 if abs(x)<1 else 0", -4, 4, 0, 1.2, 4, 4, 48, 30), s.f("exp(-x*x)", -4, 4, 0, 1.2, 56, 4, 48, 30), s.t(48, 14, "*"),
             s.f("max(0,1-abs(x)/2)", -4, 4, 0, 1.2, 4, 44, 100, 30, "r"), s.l(4, 74, 104, 74))),

C("Maths", "Théorème de Stokes",
  "La circulation d'un champ le long d'un contour égale le *flux de son rotationnel* à travers toute surface qui s'y appuie. "
  "Il unifie Green, Gauss et l'induction de Faraday.",
  lambda s: (s.el(54, 56, 40, 12, "r"), s.f("26*sqrt(max(0,1-x*x))", -1, 1, 0, 30, 14, 26, 80, 30), s.a(90, 60, 84, 64, "r"),
             s.fo(74, "circulation ="), s.fo(86, "flux du rotationnel"))),

C("Maths", "Inégalité isopérimétrique",
  "Parmi toutes les courbes de longueur donnée, le *cercle* entoure la plus grande aire : 4πA ≤ L². "
  "Les bulles de savon et les gouttes l'appliquent spontanément.",
  lambda s: (s.c(28, 36, 20, "r"), s.r(64, 20, 96, 52), s.t(14, 62, "aire max", "r"), s.t(64, 62, "moins"), s.fo(78, "4πA ≤ L²"))),

C("Maths", "Pavage de Penrose",
  "Avec deux formes de losanges, on peut paver tout le plan *sans jamais se répéter*, avec une symétrie d'ordre 5 "
  "impossible pour un cristal. La nature en a fait les quasi-cristaux.",
  lambda s: (penrose_like(s), s.t(4, 82, "jamais périodique"))),

C("Maths", "Brachistochrone",
  "La courbe de descente la plus rapide entre deux points n'est pas la droite mais une *cycloïde* : "
  "une bille y bat toujours celle qui suit la pente rectiligne.",
  lambda s: (s.pt(8, 8), s.pt(98, 52), s.l(8, 8, 98, 52), s.p([(8 + 90 * (t - math.sin(t)) / math.pi, 8 + 44 * (1 - math.cos(t)) / 2) for t in [k / 30 * math.pi for k in range(31)]], "r", 2),
             s.t(40, 70, "cycloïde", "r"))),

C("Maths", "Chaînette",
  "Une chaîne suspendue prend la forme d'un *cosinus hyperbolique*, pas d'une parabole. Retournée, c'est l'arche "
  "idéale qui ne travaille qu'en compression (Gaudí).",
  lambda s: (s.f("cosh(x)", -2.2, 2.2, 0.8, 5, 6, 6, 96, 56, "r", 2), s.pt(6, 6), s.pt(102, 6), s.fo(76, "y = a·cosh(x/a)"))),

C("Maths", "Conjecture de Syracuse",
  "Divisez par 2 si pair, sinon faites 3n + 1 : toutes les suites testées *finissent par 4, 2, 1.* "
  "Personne n'a su le prouver, malgré la simplicité de la règle.",
  lambda s: (s.p([(6 + 5 * i, 64 - v * 0.55) for i, v in enumerate((27, 82, 41, 100, 50, 25, 76, 38, 19, 58, 29, 88, 44, 22, 11, 34, 17, 52, 26, 13, 40))], "r"),
             s.t(4, 72, "n/2  ou  3n + 1"), s.t(4, 84, "… 4, 2, 1"))),

C("Maths", "Arithmétique modulaire",
  "Compter « modulo n », c'est tourner sur une horloge de n heures : *17 ≡ 5 (mod 12).* "
  "Cette arithmétique de restes protège toutes les communications chiffrées.",
  lambda s: (s.c(40, 40, 30), [s.t(37 + 24 * math.sin(k * math.pi / 6), 34 - 24 * math.cos(k * math.pi / 6), str(k), "r" if k == 5 else "k") for k in range(12)],
             s.fo(80, "17 ≡ 5 (mod 12)"))),

C("Maths", "Petit théorème de Fermat",
  "Si p est premier et a non multiple de p, alors *a^(p−1) ≡ 1 (mod p).* "
  "Ce test de primalité rapide est au cœur du chiffrement RSA.",
  lambda s: (s.fo(10, "a^(p−1) ≡ 1 (mod p)"), s.tc(36, "2⁶ = 64 = 9·7 + 1"), s.tc(50, "≡ 1 (mod 7)", "r"))),

C("Maths", "Restes chinois",
  "Connaître les restes d'un nombre dans des divisions par des entiers premiers entre eux *détermine ce nombre* "
  "(à leur produit près). Un général comptait ainsi ses soldats.",
  lambda s: (s.t(4, 6, "x ≡ 2 (mod 3)"), s.t(4, 18, "x ≡ 3 (mod 5)"), s.t(4, 30, "x ≡ 2 (mod 7)"), s.fo(54, "x = 23 (mod 105)"))),

C("Maths", "Principe des tiroirs",
  "Rangez n + 1 chaussettes dans n tiroirs : *un tiroir en contient au moins deux.* Évident, mais puissant : "
  "deux Parisiens ont exactement le même nombre de cheveux.",
  lambda s: ([s.r(6 + 34 * i, 40, 34 + 34 * i, 70) for i in range(3)], s.pt(14, 60), s.pt(52, 60), s.pt(84, 60, "r", 3), s.pt(94, 60, "r", 3),
             s.t(4, 76, "4 objets, 3 tiroirs"))),

C("Maths", "Raisonnement par récurrence",
  "Si une propriété est vraie au rang 0 et si, vraie au rang n, elle l'est au rang n + 1, alors elle est *vraie pour tout n* : "
  "comme une file de dominos qui tombent tous.",
  lambda s: ([s.p([(10 + 14 * i, 66), (10 + 14 * i + (14 if i < 3 else 0), 66 - 30 + (8 if i < 3 else 0))], "r" if i < 3 else "k", 3) for i in range(7)],
             s.l(4, 68, 104, 68), s.t(4, 76, "P(0), P(n) → P(n+1)"))),

C("Maths", "Theorema egregium",
  "La courbure de Gauss ne change pas si l'on plie une surface sans l'étirer : impossible donc d'*aplatir une sphère sans la déformer.* "
  "Aucune carte du monde n'est fidèle.",
  lambda s: (s.c(26, 34, 20), s.l(6, 34, 46, 34), s.a(50, 34, 62, 34, "r"), s.r(64, 16, 104, 52, "r"), s.t(4, 66, "toute carte déforme", "r"))),

# ------------------------------------------------------------------ PROBAS
C("Probas", "Loi des grands nombres",
  "La moyenne de nombreux tirages indépendants *converge vers l'espérance.* Le hasard d'un lancer est imprévisible, "
  "celui de dix mille est presque certain : c'est le fond de l'assurance.",
  lambda s: (s.g([("0.5+0.45*sin(x*1.7)/x**0.8", "r")], 1, 60, 0, 1, "n", "moy"), s.tt(6, 35, 102, 35), s.t(84, 26, "1/2"))),

C("Probas", "Théorème central limite",
  "La somme de nombreuses variables indépendantes suit presque toujours une *loi normale*, quelle que soit leur loi. "
  "D'où l'omniprésence de la courbe en cloche.",
  lambda s: (s.barres([1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1], 8, 6, 92, 50), s.f("6*exp(-((x-6)**2)/6)", 0.5, 11.5, 0, 6.2, 8, 6, 92, 50, "r", 2),
             s.t(4, 62, "2 dés → déjà une cloche"))),

C("Probas", "Théorème de Bayes",
  "Une preuve met à jour une croyance : *P(H|E) = P(E|H)·P(H)/P(E).* "
  "Une hypothèse peu probable au départ le reste souvent même après un indice favorable.",
  lambda s: (s.fo(8, "P(H|E) ="), s.fo(22, "P(E|H)·P(H) / P(E)"), s.t(4, 48, "a priori + indice"), s.t(4, 62, "→ a posteriori", "r"))),

C("Probas", "Problème de Monty Hall",
  "Trois portes, une voiture. Vous choisissez, l'animateur ouvre une porte perdante : *changer double vos chances* "
  "(2/3 contre 1/3). L'animateur, lui, sait où est la voiture.",
  lambda s: ([s.r(2 + 35 * i, 10, 34 + 35 * i, 56, "r" if i == 2 else "k") for i in range(3)], s.t(15, 30, "1"), s.t(40, 30, "chèvre", "k", "s"),
             s.t(80, 30, "?", "r", "b"), s.t(4, 64, "rester : 1/3"), s.t(4, 76, "changer : 2/3", "r"))),

C("Probas", "Paradoxe des anniversaires",
  "Dans un groupe de *23 personnes*, la probabilité que deux aient le même anniversaire dépasse 50 % : "
  "on compte les paires (253), pas les personnes.",
  lambda s: (s.g([("1-exp(-x*(x-1)/730)", "r")], 1, 60, 0, 1, "n", "P"), s.tt(6, 35, 42, 35), s.tt(42, 35, 42, 64), s.t(36, 66, "23"))),

C("Probas", "Paradoxe de Simpson",
  "Une tendance vraie dans chaque groupe peut *s'inverser* quand on regroupe les données : un traitement meilleur "
  "chez les hommes et chez les femmes peut sembler pire au total.",
  lambda s: (s.axes(6, 4, 96, 64), [s.pt(x, y) for x, y in ((14, 40), (20, 46), (26, 52))], [s.pt(x, y, "r") for x, y in ((60, 14), (66, 20), (72, 26))],
             s.l(10, 36, 32, 58), s.l(56, 10, 78, 32, "r"), s.tt(14, 52, 74, 16), s.t(6, 74, "groupes ↓  global ↑"))),

C("Probas", "Régression vers la moyenne",
  "Après un résultat extrême, le suivant est en moyenne *plus ordinaire*, car le hasard y avait contribué. "
  "On attribue à tort cet effet aux punitions ou aux traitements.",
  lambda s: (s.g(["0.5+0.3*sin(x*2.1)*cos(x*0.7)"], 0, 10, 0, 1, "", ""), s.pt(37, 12, "r", 3), s.a(40, 14, 48, 30, "r"), s.tt(6, 35, 102, 35),
             s.t(4, 72, "extrême → moyen", "r"))),

C("Probas", "Corrélation et causalité",
  "Deux grandeurs qui varient ensemble ne se causent pas forcément : un *facteur caché* peut piloter les deux. "
  "Les ventes de glaces et les noyades suivent toutes deux l'été.",
  lambda s: (s.box(30, 4, 48, 16, "été", "r", "r"), s.box(2, 54, 44, 16, "glaces"), s.box(62, 54, 44, 16, "noyades"),
             s.a(42, 22, 24, 52, "r"), s.a(66, 22, 84, 52, "r"), s.tt(48, 62, 60, 62))),

C("Probas", "Valeur p",
  "La valeur p est la probabilité d'observer un résultat au moins aussi extrême *si l'hypothèse nulle est vraie.* "
  "Ce n'est pas la probabilité que l'hypothèse soit fausse.",
  lambda s: (s.f("exp(-x*x/2)", -4, 4, 0, 1.1, 4, 4, 100, 54), s.p([(80, 58)] + [(80 + i, 58 - 54 * math.exp(-((1.9 + i * 0.08) ** 2) / 2) / 1.1) for i in range(25)] + [(104, 58)], "r", f="r"),
             s.l(4, 58, 104, 58), s.t(70, 64, "p", "r", "b"))),

C("Probas", "Loi de Benford",
  "Dans beaucoup de données réelles, le premier chiffre est 1 dans *30 % des cas* et 9 dans moins de 5 %. "
  "Le fisc s'en sert pour repérer des comptes inventés.",
  lambda s: (s.barres([30.1, 17.6, 12.5, 9.7, 7.9, 6.7, 5.8, 5.1, 4.6], 8, 6, 92, 54, ["r"] + ["k"] * 8), s.t(8, 64, "1 2 3 4 5 6 7 8 9"),
             s.fo(78, "P(d) = log(1 + 1/d)"))),

C("Probas", "Loi de Poisson",
  "Elle compte des événements *rares et indépendants* sur une période : appels, désintégrations, mutations. "
  "Un seul paramètre, λ, est à la fois sa moyenne et sa variance.",
  lambda s: (s.barres([math.exp(-3) * 3 ** k / math.factorial(k) for k in range(10)], 8, 6, 92, 54), s.fo(74, "P(k) = λᵏe^(−λ)/k!"))),

C("Probas", "Marche aléatoire",
  "Un marcheur qui fait des pas au hasard s'éloigne en moyenne de *√n* après n pas : diffusion des molécules, "
  "cours de bourse, errance d'un photon dans le Soleil (100 000 ans).",
  lambda s: (s.p([(54 + x, 40 + y) for x, y in ((0, 0), (8, 0), (8, -8), (16, -8), (16, 0), (8, 0), (8, 8), (0, 8), (0, 16), (-8, 16), (-8, 8), (-16, 8), (-16, 0), (-24, 0), (-24, -8), (-16, -8), (-16, -16), (-8, -16), (-8, -24), (0, -24))], "r"),
             s.pt(54, 40), s.fo(80, "distance ~ √n"))),

C("Probas", "Ruine du joueur",
  "Un joueur à fortune finie face à un adversaire infiniment riche, même à jeu équitable, *finit ruiné avec certitude* "
  "s'il joue indéfiniment. Le casino ne perd jamais à la longue.",
  lambda s: (s.g([("max(0,0.6+0.25*sin(x*3.1)*cos(x*1.3)-0.07*x)", "r")], 0, 10, 0, 1, "parties", "€"), s.t(84, 46, "0 €", "r"))),

C("Probas", "Loi exponentielle",
  "La durée avant un événement aléatoire à taux constant suit une loi *sans mémoire* : un atome qui a déjà vécu "
  "longtemps n'a pas plus de chances de se désintégrer maintenant.",
  lambda s: (s.g([("exp(-x)", "r")], 0, 5, 0, 1.05, "t", "P"), s.fo(76, "P(T>s+t | T>s)"), s.fo(88, "= P(T>t)"))),

C("Probas", "Méthode de Monte-Carlo",
  "Lancez des points au hasard dans un carré : la proportion qui tombe dans le quart de cercle tend vers *π/4.* "
  "Le hasard permet de calculer ce qui est trop complexe autrement.",
  lambda s: (s.r(20, 4, 88, 72), s.arc(20, 72, 68, 270, 360, "r"), [s.pt(20 + (i * 37 % 68), 4 + (i * 53 % 68), "r" if (i * 37 % 68) ** 2 + (68 - i * 53 % 68) ** 2 < 68 ** 2 else "k", 1) for i in range(60)],
             s.t(4, 78, "π ≈ 4 × rouge/total"))),

C("Probas", "Biais du survivant",
  "On n'observe que ceux qui ont survécu à une sélection. Les avions revenus criblés d'impacts indiquaient "
  "où *ne pas* blinder : les touchés ailleurs ne revenaient pas.",
  lambda s: (s.p([(54, 6), (60, 30), (100, 40), (60, 48), (58, 70), (68, 78), (40, 78), (50, 70), (48, 48), (8, 40), (48, 30)], ferme=True),
             [s.pt(x, y, "r", 1) for x, y in ((80, 40), (86, 42), (20, 40), (26, 38), (54, 60), (56, 74), (30, 42))], s.t(4, 84, "blinder ailleurs !"))),

C("Probas", "Faux positifs",
  "Un test fiable à 99 % pour une maladie touchant 1 personne sur 1000 donne *une majorité de faux positifs* : "
  "sur 1000 testés, 1 malade et ~10 positifs à tort.",
  lambda s: ([s.pt(8 + 8 * (i % 13), 8 + 8 * (i // 13), "r" if i in (3, 17, 30, 44, 51, 60, 72, 85, 93, 101) else "k", 1) for i in range(104)],
             s.pt(60, 8, "k", 3), s.t(4, 80, "1 vrai, 10 faux +", "r"))),

C("Probas", "Règle 68-95-99,7",
  "Pour une loi normale, *68 %* des valeurs tombent à moins d'un écart-type de la moyenne, 95 % à deux, 99,7 % à trois. "
  "Le « six sigma » de l'industrie vise l'exceptionnel.",
  lambda s: (s.f("exp(-x*x/2)", -3.5, 3.5, 0, 1.1, 4, 4, 100, 54), s.p([(40, 58)] + [(40 + i, 58 - 54 * math.exp(-((-1 + i / 14) ** 2) / 2) / 1.1) for i in range(29)] + [(68, 58)], "r", f="r"),
             s.l(4, 58, 104, 58), s.t(40, 62, "68 %", "r"))),

C("Probas", "Erreur de la moyenne",
  "La moyenne de n mesures fluctue *√n fois moins* qu'une mesure seule : σ/√n. Pour gagner un chiffre de précision, "
  "il faut cent fois plus de mesures.",
  lambda s: (s.f("exp(-x*x/2)", -4, 4, 0, 1.1, 4, 6, 100, 52), s.f("exp(-x*x*4.5)", -4, 4, 0, 1.1, 4, 6, 100, 52, "r"), s.l(4, 58, 104, 58),
             s.fo(70, "σ_moy = σ / √n"))),

C("Probas", "Loi de Pareto",
  "Beaucoup de phénomènes suivent une loi de puissance : *20 % des causes produisent 80 % des effets.* "
  "Richesses, tailles de villes, séismes : les extrêmes y sont fréquents.",
  lambda s: (s.barres([60, 30, 20, 15, 12, 10, 8, 7, 6, 5, 5, 4], 8, 6, 92, 54, ["r", "r"] + ["k"] * 10), s.tc(68, "80/20", "r", "b"))),

C("Probas", "Paradoxe de St-Pétersbourg",
  "Un jeu où le gain double à chaque pile consécutif a une *espérance infinie*, mais personne ne paierait cher pour y jouer : "
  "l'utilité de l'argent n'est pas linéaire.",
  lambda s: (s.t(2, 6, "½·2 + ¼·4 + ⅛·8 + …"), s.fo(26, "= 1 + 1 + 1 + … = ∞"), s.tc(52, "mais utilité ~ log(gain)"))),

C("Probas", "Chaînes de Markov",
  "Un système aléatoire dont l'avenir ne dépend que de l'*état présent*, pas du passé. Il converge souvent vers un "
  "équilibre stable : météo, génétique, prédiction de texte.",
  lambda s: (s.c(24, 30, 14), s.c(84, 30, 14, "r"), s.t(14, 24, "soleil"), s.t(76, 24, "pluie", "r"), s.a(38, 24, 70, 24), s.a(70, 38, 38, 38, "r"),
             s.t(48, 14, "0,2"), s.t(48, 40, "0,4", "r"), s.arc(24, 54, 8, 180, 360), s.arc(84, 54, 8, 180, 360, "r"))),

C("Probas", "Intervalle de confiance",
  "Un intervalle à 95 % est construit par une méthode qui *capture la vraie valeur 95 fois sur 100.* "
  "Une fois calculé, il la contient ou non : la probabilité porte sur la méthode.",
  lambda s: (s.l(54, 4, 54, 78, "r"), [s.l(30 + (i * 13 % 30), 6 + 7 * i, 50 + (i * 13 % 30), 6 + 7 * i, "r" if i == 6 else "k", 2) for i in range(10)],
             s.t(4, 80, "1 sur 20 manque", "r"))),

C("Probas", "Aiguille de Buffon",
  "Lâchez une aiguille sur un parquet de lames de même largeur qu'elle : elle chevauche une rainure avec la "
  "probabilité *2/π.* Le hasard mesure π.",
  lambda s: ([s.l(4, 10 + 20 * k, 104, 10 + 20 * k) for k in range(4)], s.l(20, 14, 34, 36, "r"), s.l(50, 34, 70, 30), s.l(76, 44, 90, 62, "r"),
             s.fo(76, "P = 2/π"))),

C("Probas", "Collectionneur de vignettes",
  "Pour réunir n vignettes tirées au hasard, il faut en moyenne n·(1 + 1/2 + … + 1/n) ≈ *n ln n* tirages. "
  "Les dernières coûtent le plus cher : pour 100 vignettes, ~519 achats.",
  lambda s: (s.g([("1/(1-x)", "r")], 0, 0.95, 0, 22, "album rempli", "coût"), s.t(28, 20, "dernières", "r"), s.t(28, 30, "très chères", "r"))),
]
