"""Cartes : chimie (55)."""
import math

from schemas import C


def tetra(s, cx, cy, centre="C", sub=("H", "H", "H", "H"), c="k"):
    s.at(cx, cy, centre, c)
    pos = [(cx, cy - 22), (cx - 20, cy + 12), (cx + 20, cy + 12), (cx + 6, cy + 18)]
    for (x, y), lab in zip(pos[:3], sub[:3]):
        s.li(cx, cy, x, y)
        s.at(x, y, lab)
    s.tt(cx + 4, cy + 5, cx + 12, cy + 18)
    s.t(cx + 12, cy + 16, sub[3])


def profil(s, pts, c="k", bx=6, by=4, bw=96, bh=60):
    """Profil d'énergie par points de contrôle (t, niveau 0..1), interpolé en cosinus."""
    out = []
    for i in range(len(pts) - 1):
        (t0, v0), (t1, v1) = pts[i], pts[i + 1]
        for k in range(12):
            u = k / 12
            w = (1 - math.cos(math.pi * u)) / 2
            out.append((bx + bw * (t0 + (t1 - t0) * u), by + bh - bh * (v0 + (v1 - v0) * w)))
    out.append((bx + bw * pts[-1][0], by + bh - bh * pts[-1][1]))
    s.p(out, c)


CARTES = [
C("Chimie", "Principe de Le Chatelier",
  "Un équilibre perturbé (concentration, pression, température) se déplace *dans le sens qui s'oppose* à la perturbation. "
  "Haber l'exploite : haute pression pour former l'ammoniac.",
  lambda s: (s.t(4, 10, "N₂ + 3H₂", "k", "n"), s.eq(54, 16, 70), s.t(74, 10, "2NH₃", "r", "n"),
             s.t(4, 40, "P ↑ : moins de molécules"), s.a(30, 54, 80, 54, "r"), s.t(4, 66, "→ côté NH₃", "r"))),

C("Chimie", "Loi d'action de masse",
  "À l'équilibre, le rapport des activités des produits sur celles des réactifs, élevées à leurs coefficients, "
  "vaut une *constante K* qui ne dépend que de la température.",
  lambda s: (s.t(8, 8, "aA + bB", "k", "n"), s.eq(54, 14, 70), s.t(74, 8, "cC", "k", "n"),
             s.fo(36, "K = [C]ᶜ / [A]ᵃ[B]ᵇ"), s.tc(60, "K > 1 : produits favorisés"), s.tc(72, "K < 1 : réactifs"))),

C("Chimie", "Loi d'Arrhenius",
  "La constante de vitesse croît exponentiellement avec la température : *k = A·e^(−Ea/RT).* "
  "Ordre de grandeur courant : +10 °C double la vitesse.",
  lambda s: (s.g([("exp(-3/x)", "r")], 0.3, 5, 0, 0.6, "T", "k"), s.fo(80, "k = A·e^(−Ea/RT)"))),

C("Chimie", "Catalyse",
  "Un catalyseur ouvre un chemin réactionnel d'*énergie d'activation plus basse* : la réaction va plus vite, "
  "sans changer l'équilibre ni être consommé.",
  lambda s: (s.axes(6, 4, 96, 60, "", "E"), profil(s, [(0, .35), (.2, .35), (.5, .95), (.8, .1), (1, .1)]),
             profil(s, [(0, .35), (.2, .35), (.5, .6), (.8, .1), (1, .1)], "r"), s.t(64, 2, "sans"), s.t(4, 26, "avec", "r"),
             s.t(6, 72, "même ΔG, Ea plus basse", "r"))),

C("Chimie", "Enthalpie libre de Gibbs",
  "Une transformation est spontanée à T et P constantes si *ΔG = ΔH − TΔS < 0.* "
  "Une réaction endothermique peut donc se faire si elle crée assez de désordre.",
  lambda s: (s.fo(6, "ΔG = ΔH − TΔS"), s.g([("1-0.5*x", "r")], 0, 4, -1.2, 1.2, "T", "ΔG", by=26, bh=48, oy=24),
             s.t(66, 66, "spontané", "r"))),

C("Chimie", "Loi de Hess",
  "L'enthalpie est une fonction d'état : la chaleur d'une réaction *ne dépend pas du chemin.* "
  "On calcule une ΔH impossible à mesurer en additionnant des réactions connues.",
  lambda s: (s.t(4, 8, "A", "k", "b"), s.t(96, 8, "C", "k", "b"), s.t(50, 64, "B", "k", "b"), s.a(14, 14, 92, 14, "r"),
             s.a(10, 20, 48, 62), s.a(60, 62, 96, 20), s.t(30, 2, "ΔH", "r"), s.t(2, 44, "ΔH₁"), s.t(84, 44, "ΔH₂"),
             s.fo(80, "ΔH = ΔH₁ + ΔH₂"))),

C("Chimie", "Équation de Nernst",
  "Le potentiel d'une électrode dépend des concentrations : *E = E° − (RT/nF)·ln Q.* "
  "À 25 °C, chaque facteur 10 décale le potentiel de 59 mV/n.",
  lambda s: (s.fo(4, "E = E° − (0,059/n)"), s.fo(16, "· log Q"), s.g([("0.3+0.25*log10(x)", "r")], 0.01, 100, -0.3, 1, "Q", "E", by=34, bh=44))),

C("Chimie", "Henderson-Hasselbalch",
  "Pour un couple acide/base, *pH = pKa + log([A⁻]/[AH]).* "
  "À pH = pKa, les deux formes sont à parts égales ; près de là, la solution est un tampon.",
  lambda s: (s.g([("4+log10(x/(1-x))", "r")], 0.02, 0.98, 2, 6, "base ajoutée", "pH"), s.tt(6, 35, 54, 35), s.t(56, 28, "pKa"),
             s.t(6, 84, "plateau = tampon", "r"))),

C("Chimie", "Titrage acide-base",
  "En ajoutant une base à un acide, le pH monte lentement puis fait un *saut brusque à l'équivalence*, "
  "quand les quantités sont égales. Un indicateur coloré le repère.",
  lambda s: (s.g([("7+5.5*tanh(12*(x-0.5))", "r")], 0, 1, 0, 14, "V base", "pH"), s.tt(54, 6, 54, 64), s.t(32, 10, "Véq"))),

C("Chimie", "Théorie VSEPR",
  "Les paires d'électrons autour d'un atome *se repoussent* et s'écartent au maximum : "
  "CH₄ est tétraédrique (109,5°), H₂O coudée (104,5°) à cause de ses doublets non liants.",
  lambda s: (tetra(s, 30, 36), s.at(82, 40, "O", "r"), s.li(82, 40, 68, 58), s.li(82, 40, 96, 58), s.at(68, 58, "H"),
             s.at(96, 58, "H"), s.t(76, 20, "··", "r", "b"), s.t(18, 78, "109,5°"), s.t(70, 78, "104,5°", "r"))),

C("Chimie", "Hybridation des orbitales",
  "Le carbone mélange son orbitale 2s et ses 2p en *orbitales hybrides* : sp³ (tétraèdre), sp² (plan, 120°), "
  "sp (linéaire). D'où la géométrie de l'éthane, de l'éthylène et de l'acétylène.",
  lambda s: (s.t(4, 6, "sp³"), tetra(s, 26, 40), s.t(60, 6, "sp²", "r"), s.at(74, 40, "C", "r"),
             s.li(74, 40, 74, 18), s.li(74, 40, 55, 52), s.li(74, 40, 93, 52), s.t(62, 70, "120°", "r"))),

C("Chimie", "Règle de Hückel",
  "Un cycle plan et entièrement conjugué est *aromatique*, donc exceptionnellement stable, s'il porte "
  "*4n + 2 électrons π* : 6 pour le benzène. Avec 4n, il est antiaromatique.",
  lambda s: (s.hex(30, 34, 18, "k", True), s.t(18, 60, "6 e⁻ π", "r"), s.p([(70, 22), (96, 22), (96, 48), (70, 48)], ferme=True),
             s.l(72, 26, 94, 26), s.l(72, 44, 94, 44), s.t(66, 60, "4 e⁻ π"), s.fo(80, "4n + 2"))),

C("Chimie", "Chiralité",
  "Une molécule *non superposable à son image* dans un miroir existe sous deux formes, les énantiomères, "
  "aux effets biologiques parfois opposés (thalidomide).",
  lambda s: (s.tt(54, 2, 54, 86), tetra(s, 26, 38, "C", ("A", "B", "D", "E")), s.at(82, 38, "C", "r"),
             s.li(82, 38, 82, 16), s.at(82, 16, "A"), s.li(82, 38, 102, 50), s.at(102, 50, "B"), s.li(82, 38, 62, 50), s.at(62, 50, "D"),
             s.t(80, 56, "E"), s.t(2, 80, "miroir"))),

C("Chimie", "Règle de Markovnikov",
  "Dans l'addition de HX sur un alcène, H se fixe sur le carbone *déjà le plus hydrogéné* : "
  "on passe par le carbocation le plus stable (le plus substitué).",
  lambda s: (s.t(2, 8, "CH₃–CH=CH₂ + HBr", "k", "s"), s.a(54, 24, 54, 38), s.t(10, 42, "CH₃–CHBr–CH₃", "r", "n"),
             s.t(10, 62, "via C⁺ secondaire"), s.t(10, 74, "(plus stable)"))),

C("Chimie", "Substitution SN2",
  "Le nucléophile attaque le carbone *à l'opposé* du groupe partant, en une seule étape : "
  "la configuration s'inverse comme un parapluie retourné (inversion de Walden).",
  lambda s: (s.t(2, 30, "Nu⁻", "r", "b"), s.a(22, 36, 38, 36, "r"), s.at(52, 36, "C"), s.li(52, 36, 86, 36), s.t(86, 30, "X", "k", "b"),
             s.li(52, 36, 44, 16), s.li(52, 36, 44, 56), s.li(52, 36, 62, 14), s.fo(76, "v = k[RX][Nu]"))),

C("Chimie", "Substitution SN1",
  "Le groupe partant s'en va d'abord, laissant un *carbocation plan* que le nucléophile attaque par l'une ou l'autre face : "
  "le produit est racémisé. Favorisée sur les carbones tertiaires.",
  lambda s: (s.at(54, 30, "C⁺", "r", 8), s.li(54, 30, 30, 30), s.li(54, 30, 70, 14), s.li(54, 30, 70, 46),
             s.a(54, 4, 54, 18), s.a(54, 64, 54, 42), s.t(58, 2, "Nu"), s.t(58, 56, "Nu"), s.fo(78, "v = k[RX]"))),

C("Chimie", "Élimination E2",
  "La base arrache un H pendant que le groupe partant s'en va, en une étape : H et X doivent être "
  "*anti-périplanaires*, ce qui fixe la géométrie de l'alcène formé.",
  lambda s: (s.at(36, 40, "C"), s.at(72, 40, "C"), s.li(36, 40, 72, 40), s.li(36, 40, 36, 14), s.at(36, 14, "H", "r"),
             s.li(72, 40, 72, 66), s.at(72, 66, "X", "r"), s.t(6, 4, "B⁻"), s.a(14, 12, 28, 14), s.t(82, 74, "anti", "r"))),

C("Chimie", "Réaction de Diels-Alder",
  "Un diène et un diénophile s'unissent en un cyclohexène en *une seule étape concertée* : deux liaisons C–C "
  "se forment à la fois, avec une stéréochimie parfaitement contrôlée.",
  lambda s: (s.p([(8, 20), (18, 10), (30, 10), (40, 20)]), s.l(9, 22, 18, 13), s.l(31, 13, 39, 22), s.l(14, 34, 34, 34), s.l(14, 37, 34, 37),
             s.a(46, 26, 60, 26), s.hex(84, 26, 16), s.l(78, 14, 90, 14, "w"), s.l(76, 13, 92, 13, "r"),
             s.fo(62, "[4 + 2]"))),

C("Chimie", "Contrôle cinétique ou thermo.",
  "À basse température, on obtient le produit formé *le plus vite* (barrière basse) ; à haute température, "
  "l'équilibre s'établit et le produit *le plus stable* l'emporte.",
  lambda s: (s.axes(6, 4, 96, 60, "", "E"), profil(s, [(.42, .5), (.58, .5)], "k", 6, 4, 96, 60),
             profil(s, [(.42, .5), (.24, .8), (.04, .3)], "k"), profil(s, [(.58, .5), (.72, .95), (.95, .1)], "r"), profil(s, [(.5, .5), (.72, .95), (.95, .1)], "r"),
             s.t(4, 70, "cinétique"), s.t(64, 70, "thermo", "r"))),

C("Chimie", "Règles de Woodward-Hoffmann",
  "La *symétrie des orbitales* se conserve pendant une réaction concertée : une cycloaddition [4+2] se fait à "
  "la chaleur, une [2+2] seulement sous lumière.",
  lambda s: (s.box(4, 8, 46, 18, "[4+2]"), s.t(56, 12, "chaleur : oui"), s.box(4, 38, 46, 18, "[2+2]", "r", "r"),
             s.t(56, 42, "lumière", "r"), s.tc(72, "HOMO–LUMO en phase"))),

C("Chimie", "Théorie HSAB",
  "Les acides *durs* (petits, peu polarisables) s'associent aux bases dures, les *mous* aux bases molles. "
  "Le mercure aime le soufre, l'aluminium préfère l'oxygène.",
  lambda s: (s.c(24, 24, 7), s.c(24, 56, 7, "k", "k"), s.c(80, 28, 12, "r"), s.c(80, 62, 12, "r", "r"),
             s.t(2, 4, "dur"), s.t(66, 2, "mou", "r"), s.t(2, 72, "Al³⁺–O"), s.t(62, 80, "Hg²⁺–S", "r"))),

C("Chimie", "Électronégativité",
  "Tendance d'un atome à *attirer les électrons* d'une liaison. Elle croît vers le fluor (4,0 sur l'échelle de Pauling) "
  "et polarise les liaisons : δ+ d'un côté, δ− de l'autre.",
  lambda s: (s.at(26, 30, "H"), s.at(80, 30, "F", "r", 9), s.li(26, 30, 80, 30), s.t(18, 10, "δ+"), s.t(74, 6, "δ−", "r"),
             s.a(40, 46, 68, 46, "r"), s.t(4, 62, "H 2,2   C 2,6   O 3,4"), s.t(4, 74, "F 4,0", "r"))),

C("Chimie", "Liaison hydrogène",
  "Un H lié à un atome très électronégatif (O, N, F) est attiré par un doublet voisin. Ces liaisons expliquent que l'eau "
  "*bout à 100 °C* alors que H₂S bout à −60 °C.",
  lambda s: (s.at(20, 30, "O"), s.li(20, 30, 20, 52), s.at(20, 52, "H"), s.li(20, 30, 40, 22), s.at(40, 22, "H"),
             s.tt(46, 24, 64, 30, "r"), s.at(70, 32, "O"), s.li(70, 32, 88, 22), s.at(88, 22, "H"), s.li(70, 32, 76, 52), s.at(76, 52, "H"),
             s.t(30, 68, "liaison H", "r"))),

C("Chimie", "Forces de London",
  "Même une molécule apolaire a des *dipôles instantanés* qui en induisent chez ses voisines : une attraction faible "
  "mais universelle. Elle tient les pattes du gecko au plafond.",
  lambda s: (s.el(26, 34, 18, 12), s.el(80, 34, 18, 12), s.t(12, 28, "δ−", "r"), s.t(32, 28, "δ+"), s.t(66, 28, "δ−", "r"), s.t(86, 28, "δ+"),
             s.tt(44, 34, 62, 34, "r"), s.tc(62, "E ~ −1/r⁶"))),

C("Chimie", "Loi de Beer-Lambert",
  "L'absorbance d'une solution est *proportionnelle à sa concentration* et à l'épaisseur traversée : A = ε·l·c. "
  "Base de tous les dosages par spectrophotométrie.",
  lambda s: (s.a(2, 30, 30, 30, "r"), s.r(32, 14, 66, 46), s.a(68, 30, 100, 30), s.t(40, 50, "l"), s.t(4, 16, "I₀", "r"), s.t(86, 16, "I"),
             s.fo(70, "A = ε·l·c"))),

C("Chimie", "Loi de Raoult",
  "Dans une solution idéale, la pression de vapeur de chaque constituant vaut sa *fraction molaire* multipliée par "
  "sa pression de vapeur pure : p = x·p°. Base de la distillation.",
  lambda s: (s.g(["0.3+0.6*x", ("0.6*x", "r"), "0.3*(1-x)"], 0, 1, 0, 1, "x_B", "p"), s.t(70, 6, "total"), s.t(76, 34, "p_B", "r"))),

C("Chimie", "Cryoscopie",
  "Un soluté *abaisse la température de congélation* d'un solvant proportionnellement à sa molalité : ΔT = K·m·i. "
  "On sale les routes pour cela ; ça permet aussi de mesurer des masses molaires.",
  lambda s: (s.fo(8, "ΔT = K·m·i"), s.t(4, 34, "eau pure : 0 °C"), s.t(4, 48, "+ sel : −10 °C", "r"), s.tc(70, "dépend du nombre de"),
             s.tc(80, "particules dissoutes"))),

C("Chimie", "Loi de Henry",
  "La quantité de gaz dissous dans un liquide est *proportionnelle à sa pression partielle.* "
  "À l'ouverture d'un champagne, la pression chute et le CO₂ ressort en bulles.",
  lambda s: (s.r(30, 20, 78, 80), s.l(30, 30, 78, 30), [s.c(40 + 9 * (i % 4), 40 + 10 * (i // 4), 2, "r") for i in range(12)],
             s.a(54, 4, 54, 18), s.t(58, 2, "P"), s.fo(86, "c = k·P"))),

C("Chimie", "Diagramme de phases",
  "Pression et température fixent l'état d'un corps. Au *point triple*, solide, liquide et gaz coexistent ; "
  "au-delà du point critique, liquide et gaz ne se distinguent plus.",
  lambda s: (s.axes(6, 4, 96, 64, "T", "P"), s.p([(10, 66), (40, 40)]), s.p([(40, 40), (50, 8)]), s.p([(40, 40), (92, 14)], "r"),
             s.pt(40, 40, "r", 3), s.pt(92, 14, "k", 2), s.t(12, 20, "solide"), s.t(54, 20, "liquide"), s.t(56, 50, "gaz"),
             s.t(28, 44, "T", "r", "b"))),

C("Chimie", "Règle des phases",
  "Le nombre de paramètres qu'on peut varier librement vaut *v = c + 2 − φ* (constituants, phases). "
  "Au point triple de l'eau, v = 0 : température et pression sont imposées.",
  lambda s: (s.fo(8, "v = c + 2 − φ"), s.t(4, 34, "1 phase : v = 2"), s.t(4, 48, "2 phases : v = 1"), s.t(4, 62, "3 phases : v = 0", "r"))),

C("Chimie", "Orbitales moléculaires",
  "En se combinant, les orbitales atomiques forment des orbitales *liantes et antiliantes.* Elles prédisent que O₂ "
  "possède deux électrons célibataires : il est attiré par un aimant.",
  lambda s: (s.niveaux([.2, .45, .7], 34, 74, 8, 72), s.l(6, 50, 22, 50), s.l(86, 50, 102, 50), s.t(76, 20, "π*", "r"),
             s.t(44, 14, "↑    ↑", "r", "b"), s.t(44, 38, "↑↓ ↑↓", "k", "b"), s.t(78, 46, "π"), s.t(4, 80, "O₂ paramagnétique", "r"))),

C("Chimie", "Théorie du champ cristallin",
  "Les ligands lèvent la dégénérescence des orbitales d d'un métal : l'écart Δ correspond souvent à de la lumière visible. "
  "D'où les *couleurs vives* des complexes et des pierres précieuses.",
  lambda s: (s.l(6, 40, 30, 40), s.t(10, 44, "d"), s.l(50, 18, 76, 18, "r"), s.l(80, 18, 104, 18, "r"), s.l(46, 62, 62, 62), s.l(66, 62, 82, 62), s.l(86, 62, 102, 62),
             s.aa(40, 20, 40, 60), s.t(28, 32, "Δ", "r", "b"), s.t(4, 76, "Δ = hν absorbé"))),

C("Chimie", "Effet chélate",
  "Un ligand qui saisit un métal par plusieurs points (EDTA, hème) forme un complexe *bien plus stable* que plusieurs "
  "ligands simples : l'entropie y gagne en libérant des molécules.",
  lambda s: (s.at(54, 40, "M", "r", 8), s.p([(30, 18), (20, 40), (30, 62)]), s.p([(78, 18), (88, 40), (78, 62)]),
             [s.li(54, 40, x, y) for x, y in ((30, 18), (30, 62), (78, 18), (78, 62))], s.t(2, 76, "« pince » = chélate", "r"))),

C("Chimie", "Étape cinétiquement limitante",
  "Dans une suite d'étapes, la *plus lente* impose la vitesse de l'ensemble, comme le goulot d'une bouteille. "
  "Accélérer les autres ne sert à rien.",
  lambda s: (s.chaine(["A", "B", "C", "D"], 20), s.t(36, 38, "lente", "r"), s.p([(30, 70), (48, 70), (52, 80), (56, 70), (78, 70)], "r"),
             s.t(4, 86, "goulot d'étranglement"))),

C("Chimie", "État quasi stationnaire",
  "Un intermédiaire très réactif est consommé aussi vite qu'il se forme : sa concentration reste *faible et constante* "
  "(d[I]/dt ≈ 0). Elle simplifie les lois de vitesse.",
  lambda s: (s.g(["exp(-x)", ("0.08*(1-exp(-6*x))*exp(-0.05*x)*10*0.3", "r"), "1-exp(-x)"], 0, 5, 0, 1.05, "t", "c"),
             s.t(66, 30, "[I] ≈ cste", "r"), s.fo(80, "d[I]/dt ≈ 0"))),

C("Chimie", "Équation d'Eyring",
  "La vitesse d'une réaction se relie à l'enthalpie libre d'activation : *k = (k_B T/h)·e^(−ΔG‡/RT).* "
  "Le facteur k_B T/h ≈ 6·10¹² s⁻¹ est une fréquence universelle.",
  lambda s: (s.axes(6, 4, 96, 60, "", "G"), profil(s, [(0, .2), (.2, .2), (.5, .85), (.8, .05), (1, .05)]),
             s.aa(30, 52, 30, 14, "r"), s.t(34, 26, "ΔG‡", "r"), s.fo(72, "k = (k_BT/h)·"), s.fo(84, "e^(−ΔG‡/RT)"))),

C("Chimie", "Effet isotopique cinétique",
  "Remplacer H par D ralentit une réaction si la liaison C–H se rompt dans l'*étape limitante* (k_H/k_D ≈ 2 à 7) : "
  "un outil pour sonder les mécanismes.",
  lambda s: (s.f("0.002*(x-50)**2", 10, 90, 0, 3.5, 6, 8, 96, 60), s.l(30, 52, 82, 52), s.l(36, 58, 76, 58, "r"),
             s.t(84, 46, "C–H"), s.t(78, 56, "C–D", "r"), s.t(6, 74, "énergie de point zéro"))),

C("Chimie", "Déplacement chimique en RMN",
  "Dans un champ magnétique, chaque noyau ¹H résonne à une fréquence légèrement différente selon les électrons qui "
  "*le blindent* : le spectre révèle l'environnement de chaque H.",
  lambda s: (s.l(4, 64, 104, 64), [s.l(x, 64, x, 64 - h, "r" if i == 2 else "k", 2) for i, (x, h) in enumerate(((20, 20), (24, 30), (60, 44), (88, 26)))],
             s.t(4, 68, "10  δ (ppm)  0"), s.t(50, 12, "CH₃", "r"))),

C("Chimie", "Spectroscopie infrarouge",
  "Chaque liaison vibre comme un ressort à une fréquence ν = (1/2π)√(k/μ) : elle absorbe l'IR correspondant. "
  "Le C=O se repère vers *1700 cm⁻¹*.",
  lambda s: (s.at(20, 24, "C"), s.ressort(26, 24, 66, 5, 4), s.at(72, 24, "O", "r"), s.l(4, 50, 104, 50),
             s.f("1-0.8*exp(-((x-60)/4)**2)-0.4*exp(-((x-25)/6)**2)", 0, 100, 0, 1, 4, 44, 100, 40),
             s.t(56, 80, "C=O", "r"))),

C("Chimie", "Spectrométrie de masse",
  "Les molécules sont ionisées, accélérées puis triées selon leur *rapport masse/charge* : leurs fragments forment une "
  "empreinte qui identifie la molécule et donne sa masse exacte.",
  lambda s: (s.l(4, 64, 104, 64), [s.l(x, 64, x, 64 - h, "k", 2) for x, h in ((20, 14), (34, 30), (50, 18), (66, 46), (92, 22))],
             s.l(92, 64, 92, 42, "r", 2), s.t(80, 30, "M⁺", "r"), s.t(40, 68, "m/z"))),

C("Chimie", "Chromatographie",
  "Les composés d'un mélange se *partagent* différemment entre une phase mobile et une phase stationnaire : "
  "ils migrent à des vitesses différentes et se séparent.",
  lambda s: (s.r(40, 4, 68, 80), s.l(40, 70, 68, 70), s.pt(54, 70), s.el(54, 50, 6, 3, "k", "k"), s.el(54, 22, 6, 3, "r", "r"),
             s.t(72, 12, "peu", "r"), s.t(72, 22, "retenu", "r"), s.t(72, 46, "retenu"), s.t(4, 86, "Rf = d / d_front"))),

C("Chimie", "Lois de Faraday",
  "La quantité de matière déposée par électrolyse est *proportionnelle à la charge* qui passe : "
  "n = Q/(zF), avec F = 96 485 C par mole d'électrons.",
  lambda s: (s.r(14, 30, 94, 80), s.l(34, 10, 34, 64, "k", 3), s.l(74, 10, 74, 64, "r", 3), s.l(34, 10, 74, 10), s.r(46, 4, 62, 16, "k", "w"),
             s.t(48, 4, "+ −"), s.fo(86, "n = I·t / (z·F)"))),

C("Chimie", "Pile de Daniell",
  "Le zinc s'oxyde, le cuivre se réduit, et les électrons passent par le fil : une pile transforme une réaction "
  "d'*oxydoréduction* en courant. Ici E ≈ 1,1 V.",
  lambda s: (s.r(6, 40, 46, 86), s.r(62, 40, 102, 86), s.l(26, 20, 26, 70, "k", 3), s.l(82, 20, 82, 70, "r", 3), s.l(26, 20, 82, 20),
             s.a(40, 14, 70, 14), s.t(44, 2, "e⁻"), s.t(14, 74, "Zn"), s.t(70, 74, "Cu", "r"), s.p([(40, 46), (40, 34), (68, 34), (68, 46)]))),

C("Chimie", "Anode sacrificielle",
  "Un métal plus réducteur (zinc, magnésium) relié à l'acier *s'oxyde à sa place* : il se sacrifie et protège "
  "coques de bateaux, chauffe-eau et pipelines.",
  lambda s: (s.r(4, 20, 104, 44), s.t(30, 26, "coque acier"), s.r(40, 46, 68, 60, "r", "r"), s.t(42, 62, "Zn", "r"),
             s.a(54, 66, 54, 80, "r"), s.t(26, 82, "Zn → Zn²⁺", "r"))),

C("Chimie", "Polymérisation radicalaire",
  "Un radical ouvre la double liaison d'un monomère et crée un nouveau radical en bout de chaîne : *amorçage, propagation, "
  "terminaison.* Ainsi naissent polyéthylène et PVC.",
  lambda s: (s.t(2, 6, "R•", "r", "b"), s.a(16, 12, 26, 12), s.t(28, 6, "R–CH₂–CH₂•", "k"), s.t(2, 28, "+ n CH₂=CH₂"),
             s.a(54, 42, 54, 52), s.t(4, 56, "R–(CH₂–CH₂)ₙ•", "r", "n"))),

C("Chimie", "Mésomérie",
  "Quand les électrons sont *délocalisés*, aucune formule de Lewis ne suffit : la molécule réelle est un hybride des "
  "formes limites, plus stable que chacune d'elles.",
  lambda s: (s.hex(24, 30, 14), s.l(16, 20, 32, 20), s.hex(84, 30, 14), s.l(76, 40, 92, 40), s.aa(44, 30, 64, 30),
             s.a(54, 50, 54, 60), s.hex(54, 76, 12, "r", True))),

C("Chimie", "Effet inductif",
  "Un atome électronégatif *attire les électrons le long des liaisons σ* ; l'effet s'atténue avec la distance. "
  "L'acide trichloroacétique est 10 000 fois plus acide que l'acétique.",
  lambda s: (s.t(4, 10, "Cl₃C–COOH", "r", "n"), s.t(4, 24, "pKa 0,7", "r"), s.t(4, 46, "H₃C–COOH", "k", "n"), s.t(4, 60, "pKa 4,8"),
             s.a(70, 38, 40, 38, "r"))),

C("Chimie", "Acidité et base conjuguée",
  "Un acide est d'autant plus fort que sa *base conjuguée est stable* : charge délocalisée, atome électronégatif ou "
  "gros. Le phénol est bien plus acide que l'éthanol.",
  lambda s: (s.hex(30, 34, 16, "k", True), s.li(30, 18, 30, 4), s.t(34, 0, "O⁻", "r"), s.tt(16, 50, 44, 50, "r"),
             s.t(56, 20, "charge", "r"), s.t(56, 30, "délocalisée", "r"), s.t(4, 66, "pKa : phénol 10"), s.t(4, 78, "éthanol 16"))),

C("Chimie", "Tautomérie céto-énolique",
  "Une cétone est en équilibre avec son énol par simple *migration d'un H et d'une double liaison.* "
  "La forme céto domine, mais l'énol est la clé de nombreuses réactions.",
  lambda s: (s.t(2, 10, "–CH₂–C(=O)–", "k", "n"), s.eq(40, 34, 68), s.t(2, 50, "–CH=C(OH)–", "r", "n"),
             s.t(4, 72, "céto : forme majoritaire"))),

C("Chimie", "Réaction de Maillard",
  "Au-delà de ~140 °C, sucres réducteurs et acides aminés réagissent en cascade et forment des *centaines d'arômes* "
  "et de pigments bruns : croûte du pain, viande grillée, café.",
  lambda s: (s.box(4, 8, 40, 16, "sucre"), s.t(48, 10, "+"), s.box(60, 8, 44, 16, "ac. aminé"), s.a(54, 30, 54, 44, "r"),
             s.box(16, 48, 76, 16, "arômes bruns", "r", "r"), s.t(4, 74, "> 140 °C"))),

C("Chimie", "Règle de Klechkowski",
  "Les électrons remplissent les sous-couches par *n + l croissant* : 1s 2s 2p 3s 3p 4s 3d… "
  "C'est pourquoi le potassium place un électron en 4s avant de remplir la 3d.",
  lambda s: ([s.t(4 + 22 * j, 4 + 12 * i, f"{i+1}{'spdf'[j]}", "k") for i in range(5) for j in range(min(i + 1, 4))],
             [s.a(10 + 22 * k, 4 + 12 * (k + 2) + 2, 4 + 22 * 0 + 4, 4 + 12 * (2 * k + 2) - 50) for k in range(0)],
             s.a(28, 25, 14, 31, "r"), s.a(28, 37, 14, 43, "r"), s.a(50, 37, 14, 55, "r"), s.a(50, 49, 36, 55, "r"), s.t(4, 72, "ordre : n + l"))),

C("Chimie", "Nucléation",
  "Former un cristal coûte une énergie de surface : sous un *rayon critique*, le germe se redissout. "
  "D'où la surfusion et le rôle des poussières ou des grattages.",
  lambda s: (s.g([("3*x*x-2*x*x*x", "r")], 0, 1.7, -2, 1.3, "r", "ΔG", oy=36), s.tt(54, 10, 54, 64), s.t(50, 66, "r*"))),

C("Chimie", "Diagramme d'Ellingham",
  "En traçant l'enthalpie libre de formation des oxydes en fonction de T, on voit quel métal peut *réduire* l'oxyde "
  "d'un autre : celui dont la droite est plus bas. Ainsi le carbone réduit le fer.",
  lambda s: (s.axes(6, 4, 96, 60, "T", "ΔG°"), s.l(8, 50, 100, 26), s.l(8, 24, 100, 56, "r"), s.t(88, 14, "Fe"), s.t(92, 44, "C", "r"),
             s.t(6, 72, "sous la droite : réducteur"))),

C("Chimie", "Réaction oscillante",
  "Loin de l'équilibre, certaines réactions (Belousov-Zhabotinsky) *oscillent* : la couleur change périodiquement "
  "et des spirales apparaissent, par autocatalyse et rétroaction.",
  lambda s: (s.f("0.5+0.4*sin(x)**7", 0, 20, 0, 1, 4, 4, 100, 30, "r"), [s.arc(54, 66, r, 0, 300) for r in (6, 12, 18)])),

C("Chimie", "Produit de solubilité",
  "Un sel peu soluble précipite dès que le produit des concentrations de ses ions dépasse *Ks.* "
  "Ajouter un ion commun fait donc précipiter davantage.",
  lambda s: (s.t(4, 8, "AgCl ⇄ Ag⁺ + Cl⁻".replace("⇄", "="), "k", "n"), s.fo(32, "Ks = [Ag⁺][Cl⁻]"), s.r(34, 48, 74, 88),
             [s.pt(40 + 6 * i, 84, "k", 2) for i in range(6)], s.t(76, 70, "précipité"))),
]
