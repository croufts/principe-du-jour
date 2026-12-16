"""Cartes : biologie (40)."""
import math

from schemas import C


def helice(s, x0, x1, y, amp=12, c1="k", c2="r"):
    s.f(f"{amp}*sin(x)", 0, 4 * math.pi, -30, 30, x0, y - 30, x1 - x0, 60, c1)
    s.f(f"-{amp}*sin(x)", 0, 4 * math.pi, -30, 30, x0, y - 30, x1 - x0, 60, c2)
    for k in range(1, 16):
        xx = x0 + (x1 - x0) * k / 16
        a = amp * math.sin(4 * math.pi * k / 16)
        s.l(xx, y - a * 1.0, xx, y + a * 1.0)


CARTES = [
C("Biologie", "Dogme central",
  "L'information génétique va de l'*ADN à l'ARN* (transcription) puis *à la protéine* (traduction). "
  "Les rétrovirus comme le VIH savent remonter de l'ARN vers l'ADN.",
  lambda s: (s.chaine(["ADN", "ARN", "protéine"], 20, 16, ["k", "k", "r"]), s.t(4, 44, "transcription"), s.t(50, 58, "traduction", "r"))),

C("Biologie", "Code génétique",
  "Chaque triplet de bases (codon) désigne un acide aminé : *64 codons pour 20 acides aminés*, donc un code redondant. "
  "Il est quasi identique chez tous les êtres vivants.",
  lambda s: (s.t(4, 6, "AUG GCU UAA", "k", "n"), s.r(2, 4, 28, 18, "r"), s.t(4, 24, "Met", "r"), s.t(32, 24, "Ala"), s.t(60, 24, "stop"),
             s.fo(50, "4³ = 64 codons"), s.tc(66, "→ 20 acides aminés"))),

C("Biologie", "Sélection naturelle",
  "Les individus aux variations héréditaires les mieux adaptées *laissent plus de descendants* ; "
  "ces variations s'accumulent au fil des générations. Pas de but, seulement un tri.",
  lambda s: ([s.pt(10 + 12 * i, 14, "r" if i in (2, 6) else "k", 3) for i in range(8)], s.a(54, 22, 54, 34), [s.pt(10 + 12 * i, 44, "r" if i % 2 else "k", 3) for i in range(8)],
             s.a(54, 52, 54, 64), [s.pt(10 + 12 * i, 74, "r", 3) for i in range(8)], s.t(4, 84, "le trait favorable gagne"))),

C("Biologie", "Dérive génétique",
  "Dans une petite population, la fréquence des gènes varie *par pur hasard* d'une génération à l'autre, "
  "jusqu'à fixer ou perdre un allèle sans rapport avec son utilité.",
  lambda s: (s.g(["0.5+0.35*sin(x*1.3)*min(1,x/3)", ("min(1,max(0,0.5+0.08*x*sin(x*0.9)+0.04*x))", "r"), "max(0,0.5-0.09*x+0.1*sin(2*x))"], 0, 10, 0, 1, "générations", "fréq."))),

C("Biologie", "Équilibre de Hardy-Weinberg",
  "Sans sélection, mutation, migration ni dérive, les fréquences des génotypes restent fixes : *p² + 2pq + q² = 1.* "
  "Tout écart signale qu'une force évolutive agit.",
  lambda s: (s.fo(8, "p² + 2pq + q² = 1"), s.r(20, 30, 88, 82), s.l(54, 30, 54, 82), s.l(20, 56, 88, 56), s.t(30, 38, "AA"), s.t(62, 38, "Aa"),
             s.t(30, 64, "Aa"), s.t(62, 64, "aa", "r"))),

C("Biologie", "Lois de Mendel",
  "Chaque parent transmet *un seul des deux allèles* de chaque gène, au hasard. Croiser deux hybrides donne "
  "le rapport 3 : 1 pour un caractère dominant.",
  lambda s: (s.grille(30, 14, 2, 2, 24), s.t(36, 2, "A"), s.t(60, 2, "a"), s.t(20, 22, "A"), s.t(20, 46, "a"), s.t(36, 22, "AA"), s.t(60, 22, "Aa"),
             s.t(36, 46, "Aa"), s.t(60, 46, "aa", "r"), s.fo(72, "3 : 1"))),

C("Biologie", "Michaelis-Menten",
  "Une enzyme accélère sa réaction avec la quantité de substrat, puis *sature* quand tous ses sites sont occupés : "
  "v = V_max·[S]/(K_M + [S]).",
  lambda s: (s.g([("x/(1+x)", "r")], 0, 10, 0, 1.1, "[S]", "v"), s.tt(6, 11, 102, 11), s.t(80, 14, "V_max"), s.tt(15, 37, 15, 64), s.t(12, 66, "K_M"))),

C("Biologie", "Allostérie",
  "L'hémoglobine capte l'O₂ de façon *coopérative* : chaque molécule fixée facilite la suivante. D'où une courbe en S, "
  "idéale pour charger aux poumons et décharger dans les tissus.",
  lambda s: (s.g([("x**2.8/(1+x**2.8)", "r"), "x/(1+x)"], 0, 4, 0, 1.05, "P(O₂)", "sat."), s.t(56, 24, "Hb", "r"), s.t(56, 40, "myoglobine"))),

C("Biologie", "Potentiel d'action",
  "Quand la membrane d'un neurone dépasse un seuil, des canaux sodium s'ouvrent en cascade : un pic de *+100 mV* "
  "en 1 ms, tout-ou-rien, qui se propage le long de l'axone.",
  lambda s: (s.axes(6, 4, 96, 60, "t", "mV"), s.f("-70+110*exp(-((x-3)/0.35)**2)-15*exp(-((x-4)/0.6)**2)", 0, 10, -90, 50, 6, 4, 96, 60, "r", 2),
             s.tt(6, 40, 102, 40), s.t(76, 30, "seuil"))),

C("Biologie", "Potentiel de repos",
  "La pompe Na⁺/K⁺ consomme de l'ATP pour sortir 3 Na⁺ et rentrer 2 K⁺ : la cellule est *chargée négativement* "
  "à l'intérieur (−70 mV), comme une pile prête à servir.",
  lambda s: (s.l(4, 40, 104, 40, "k", 2), s.l(4, 46, 104, 46, "k", 2), s.r(46, 36, 62, 50, "r", "r"), s.a(50, 52, 50, 26, "r"), s.a(58, 26, 58, 52),
             s.t(26, 14, "3 Na⁺", "r"), s.t(64, 60, "2 K⁺"), s.t(4, 76, "intérieur : −70 mV", "r"))),

C("Biologie", "Chimiosmose",
  "La respiration pompe des protons à travers la membrane mitochondriale ; leur retour fait *tourner l'ATP synthase*, "
  "une turbine moléculaire qui fabrique l'ATP.",
  lambda s: (s.l(4, 40, 104, 40, "k", 2), [s.t(10 + 16 * i, 18, "H⁺", "r") for i in range(6)], s.c(54, 44, 10), s.a(54, 26, 54, 58, "r"),
             s.t(66, 60, "ATP"), s.t(4, 76, "turbine à protons"))),

C("Biologie", "Photosynthèse",
  "Les chlorophylles captent la lumière pour *couper l'eau*, libérer O₂ et stocker l'énergie ; le cycle de Calvin "
  "fixe ensuite le CO₂ en sucres : 6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂.",
  lambda s: (s.c(14, 14, 8, "r", "r"), [s.a(22 + 4 * k, 20 + 2 * k, 40 + 4 * k, 34 + 2 * k, "r") for k in range(2)], s.el(64, 44, 34, 16), s.t(46, 38, "chloroplaste"),
             s.t(4, 66, "CO₂ + H₂O"), s.t(4, 78, "→ sucre + O₂", "r"))),

C("Biologie", "Cycle de Krebs",
  "Huit réactions en boucle oxydent l'acétyl-CoA en CO₂ et chargent des transporteurs d'électrons (NADH) : "
  "*le carrefour* de tout le métabolisme.",
  lambda s: (s.cycle(["citrate", "isocitr.", "α-KG", "succinate", "malate", "oxaloac."], 54, 38, 26, ["r", "k", "k", "k", "k", "k"]), s.t(4, 78, "→ CO₂ + NADH"))),

C("Biologie", "Rendement de la respiration",
  "Oxyder complètement un glucose fournit environ *30 ATP*, contre 2 seulement par fermentation. "
  "L'oxygène a permis la vie complexe.",
  lambda s: (s.barres([2, 30], 20, 6, 70, 56, ["k", "r"]), s.t(14, 64, "ferment."), s.t(52, 64, "respiration", "r"), s.t(18, 76, "2 ATP"), s.t(56, 76, "~30 ATP", "r"))),

C("Biologie", "Repliement des protéines",
  "Une chaîne d'acides aminés *se replie seule* dans sa forme active : les résidus hydrophobes se cachent au centre, "
  "loin de l'eau. Sa séquence contient sa structure.",
  lambda s: (s.f("4*sin(x*3)", 0, 10, -10, 10, 4, 0, 100, 20), s.a(54, 24, 54, 34), s.p([(30, 46), (40, 40), (60, 42), (74, 50), (70, 64), (54, 70), (36, 66), (32, 56), (46, 52), (58, 58)], "k"),
             [s.pt(x, y, "r", 2) for x, y in ((46, 52), (58, 58), (50, 58))], s.t(4, 80, "cœur hydrophobe", "r"))),

C("Biologie", "Double hélice",
  "Deux brins d'ADN s'enroulent en sens inverse ; leurs bases s'apparient strictement *A–T et G–C.* "
  "Chaque brin est le moule de l'autre : la copie est inscrite dans la structure.",
  lambda s: (helice(s, 4, 104, 34), s.t(4, 72, "A–T   G–C", "r", "b"))),

C("Biologie", "PCR",
  "En répétant chauffage, hybridation d'amorces et copie par une polymérase, on *double l'ADN à chaque cycle* : "
  "un milliard de copies en 30 cycles. Base des tests Covid.",
  lambda s: (s.g([("2**x", "r")], 0, 10, 0, 1100, "cycles", "copies"), s.fo(78, "N = N₀·2ⁿ"))),

C("Biologie", "CRISPR-Cas9",
  "Un ARN guide conduit l'enzyme Cas9 vers une séquence précise de l'ADN qu'elle *coupe* : on peut éditer un gène "
  "presque à volonté. Inspiré d'une défense antivirale des bactéries.",
  lambda s: (s.l(4, 40, 104, 40, "k", 2), s.l(4, 46, 104, 46, "k", 2), s.el(54, 43, 18, 14, "r"), s.t(44, 20, "Cas9", "r"), s.l(54, 36, 54, 52, "w", 2),
             s.t(4, 66, "ARN guide"), s.t(4, 78, "→ coupe ciblée", "r"))),

C("Biologie", "Endosymbiose",
  "Mitochondries et chloroplastes sont d'anciennes *bactéries avalées* par une cellule il y a ~2 milliards d'années. "
  "Ils ont gardé leur propre ADN circulaire.",
  lambda s: (s.el(54, 40, 46, 30), s.c(40, 34, 8), s.t(36, 28, "N"), s.el(70, 48, 14, 7, "r"), s.c(70, 48, 3, "r"), s.t(54, 74, "mitochondrie", "r"))),

C("Biologie", "Sélection clonale",
  "Chaque lymphocyte porte un récepteur unique, tiré au hasard. Celui qui reconnaît un antigène *se multiplie* : "
  "l'immunité choisit dans un immense répertoire préexistant.",
  lambda s: ([s.c(10 + 16 * i, 14, 6, "r" if i == 3 else "k") for i in range(6)], s.a(58, 22, 58, 36, "r"), [s.c(26 + 16 * i, 48, 6, "r") for i in range(5)],
             s.t(4, 66, "le bon clone prolifère", "r"))),

C("Biologie", "Mémoire immunitaire",
  "Après une première rencontre, des lymphocytes mémoire persistent : la seconde réponse est *plus rapide et plus forte.* "
  "La vaccination provoque la première sans la maladie.",
  lambda s: (s.g([("0.3*exp(-((x-2)/0.8)**2)+exp(-((x-7)/0.7)**2)", "r")], 0, 10, 0, 1.1, "temps", "anticorps"), s.t(10, 40, "1ʳᵉ"), s.t(74, 4, "2ᵉ", "r"))),

C("Biologie", "Résistance aux antibiotiques",
  "Un antibiotique tue les bactéries sensibles et laisse *les rares résistantes* proliférer. "
  "C'est la sélection naturelle en accéléré : d'où l'usage raisonné.",
  lambda s: ([s.pt(10 + 12 * (i % 8), 12 + 10 * (i // 8), "r" if i == 9 else "k", 2) for i in range(24)], s.a(54, 44, 54, 54),
             [s.pt(10 + 12 * (i % 8), 62 + 10 * (i // 8), "r", 2) for i in range(16)])),

C("Biologie", "Loi de Kleiber",
  "Le métabolisme d'un animal croît comme sa masse *à la puissance 3/4* : une souris brûle par gramme 20 fois plus "
  "qu'un éléphant. Sans doute lié à la géométrie des réseaux vasculaires.",
  lambda s: (s.g([("0.75*x", "r")], 0, 6, 0, 5, "log M", "log P"), s.t(30, 50, "souris"), s.t(40, 8, "éléphant"), s.fo(78, "P ~ M^(3/4)"))),

C("Biologie", "Rétrocontrôle négatif",
  "Un écart déclenche une réponse qui *le corrige* : température, glycémie, pH restent stables. "
  "Le diabète est une panne de cette boucle (insuline).",
  lambda s: (s.box(30, 4, 48, 16, "capteur"), s.box(58, 44, 50, 16, "effecteur"), s.box(0, 44, 46, 16, "variable", "r", "r"),
             s.a(72, 22, 84, 42), s.a(57, 52, 47, 52, "r"), s.a(22, 42, 36, 22), s.t(48, 60, "−", "r", "b"))),

C("Biologie", "Rythme circadien",
  "Des gènes horloges s'activent et se répriment en boucle avec une *période proche de 24 h*, recalée chaque jour par la "
  "lumière. Le décalage horaire est un désaccord entre horloge et soleil.",
  lambda s: (s.g([("sin(x)", "r")], 0, 12.56, -1.2, 1.2, "", "", oy=29), s.t(4, 66, "24 h"), s.c(30, 4, 4, "r", "r"))),

C("Biologie", "Motifs de Turing",
  "Deux substances qui diffusent à des vitesses différentes, l'une activatrice et l'autre inhibitrice, créent "
  "spontanément *taches et rayures* : pelage du léopard, doigts de la main.",
  lambda s: ([s.el(10 + 20 * (i % 5) + (10 if (i // 5) % 2 else 0), 12 + 20 * (i // 5), 7, 5, "r", "r") for i in range(20)])),

C("Biologie", "Osmose",
  "L'eau traverse une membrane semi-perméable *vers la solution la plus concentrée.* Une cellule dans l'eau pure gonfle, "
  "dans l'eau salée elle se ratatine.",
  lambda s: (s.r(4, 14, 104, 70), s.tt(54, 14, 54, 70), [s.pt(70 + 8 * (i % 4), 26 + 10 * (i // 4), "r", 2) for i in range(16)], s.a(30, 44, 50, 44),
             s.t(6, 74, "eau"), s.t(66, 74, "soluté", "r"))),

C("Biologie", "Loi de Fick",
  "Le temps de diffusion croît comme le *carré de la distance* : une molécule traverse une cellule en millisecondes, "
  "mais mettrait des années pour un mètre. D'où la circulation sanguine.",
  lambda s: (s.g([("x*x", "r")], 0, 10, 0, 100, "distance", "temps"), s.fo(78, "t ~ x² / D"))),

C("Biologie", "Épigénétique",
  "Des marques chimiques sur l'ADN ou les histones (méthylations) *allument ou éteignent des gènes* sans changer leur séquence. "
  "Certaines se transmettent aux cellules filles.",
  lambda s: (helice(s, 4, 104, 30, 10), [s.pt(x, 14, "r", 3) for x in (24, 60, 84)], s.t(4, 56, "marques = interrupteurs", "r"))),

C("Biologie", "Télomères",
  "Les extrémités des chromosomes *raccourcissent à chaque division.* Trop courtes, la cellule cesse de se diviser. "
  "La télomérase les rallonge, dans les cellules souches et cancéreuses.",
  lambda s: ([s.r(10, 8 + 22 * k, 98 - 14 * k, 20 + 22 * k) for k in range(3)], [s.r(10, 8 + 22 * k, 20 - 3 * k, 20 + 22 * k, "r", "r") for k in range(3)],
             s.t(4, 74, "divisions →", "r"))),

C("Biologie", "Apoptose",
  "La cellule possède un *programme de suicide* qu'elle déclenche si elle est endommagée ou inutile. "
  "Il sculpte les doigts de l'embryon ; sa panne favorise les cancers.",
  lambda s: (s.c(18, 30, 14), s.a(34, 30, 46, 30), s.c(62, 30, 10, "r"), [s.c(84 + dx, 30 + dy, 4, "r") for dx, dy in ((0, -8), (8, 2), (-4, 8), (12, -6))],
             s.t(4, 60, "mort programmée", "r"))),

C("Biologie", "Règle de Hebb",
  "« Les neurones qui s'activent ensemble se connectent ensemble » : une synapse utilisée *se renforce.* "
  "C'est le fondement cellulaire de l'apprentissage et de la mémoire.",
  lambda s: (s.c(20, 30, 10), s.l(30, 30, 64, 30, "r", 3), s.c(76, 30, 10), s.t(34, 40, "renforcée", "r"), s.c(20, 66, 10), s.tt(30, 66, 64, 66), s.c(76, 66, 10),
             s.t(34, 72, "inutilisée"))),

C("Biologie", "Horloge moléculaire",
  "Les mutations neutres s'accumulent à un rythme à peu près constant : compter les différences entre deux espèces "
  "*date leur séparation.* Homme et chimpanzé : ~6 millions d'années.",
  lambda s: (s.l(6, 44, 34, 30), s.l(34, 30, 70, 14), s.l(34, 30, 70, 34), s.l(6, 44, 70, 60, "r"), s.t(72, 8, "homme"), s.t(72, 28, "chimp."),
             s.t(72, 54, "gorille", "r"), s.t(4, 76, "différences ~ temps"))),

C("Biologie", "Ancêtre commun universel",
  "Tous les êtres vivants partagent le même code génétique et les mêmes briques : ils descendent d'un *ancêtre commun* "
  "(LUCA) qui vivait il y a environ 4 milliards d'années.",
  lambda s: (s.pt(54, 76, "r", 4), s.l(54, 76, 20, 30), s.l(54, 76, 54, 20), s.l(54, 76, 88, 30), s.t(4, 20, "bactéries"), s.t(40, 8, "archées"), s.t(70, 20, "eucaryo."),
             s.t(60, 80, "LUCA", "r"))),

C("Biologie", "Règle des 10 %",
  "À chaque niveau d'une chaîne alimentaire, seuls *~10 % de l'énergie* passent au suivant ; le reste est respiré. "
  "D'où le petit nombre de grands prédateurs.",
  lambda s: ([s.r(54 - w / 2, 64 - 16 * k, 54 + w / 2, 78 - 16 * k, "r" if k == 3 else "k") for k, w in enumerate((96, 62, 34, 14))],
             s.t(2, 84, "plantes → herbivores"))),

C("Biologie", "Proies et prédateurs",
  "Les populations de proies et de prédateurs *oscillent en décalé* : plus de lièvres nourrit plus de lynx, qui en mangent "
  "trop et déclinent à leur tour (Lotka-Volterra).",
  lambda s: (s.g(["0.5+0.35*sin(x)", ("0.5+0.35*sin(x-1.3)", "r")], 0, 12.5, 0, 1, "t", ""), s.t(4, 72, "proies"), s.t(50, 72, "prédateurs", "r"))),

C("Biologie", "Règle de Hamilton",
  "Un comportement altruiste se répand si *r·B > C* : le bénéfice pour un apparenté, pondéré par la parenté, dépasse le coût. "
  "Explique les ouvrières stériles des fourmis.",
  lambda s: (s.fo(10, "r · B > C"), s.t(4, 34, "frère : r = 1/2"), s.t(4, 48, "cousin : r = 1/8"), s.tc(66, "« deux frères ou"), s.tc(78, "huit cousins »"))),

C("Biologie", "Spéciation",
  "Deux populations séparées (montagne, bras de mer) accumulent des différences jusqu'à *ne plus pouvoir se reproduire* "
  "entre elles : une nouvelle espèce est née.",
  lambda s: (s.l(54, 4, 54, 70, "r", 3), [s.pt(20 + 8 * (i % 3), 20 + 12 * (i // 3), "k", 3) for i in range(9)],
             [s.pt(72 + 8 * (i % 3), 20 + 12 * (i // 3), "r", 3) for i in range(9)], s.t(4, 74, "barrière → 2 espèces"))),

C("Biologie", "Bicouche lipidique",
  "Les phospholipides ont une tête qui aime l'eau et deux queues qui la fuient : dans l'eau ils *s'auto-assemblent* "
  "en membrane double, la frontière de toute cellule.",
  lambda s: ([s.pt(8 + 8 * i, 20, "r", 3) for i in range(12)], [s.l(8 + 8 * i, 23, 8 + 8 * i, 36) for i in range(12)],
             [s.l(8 + 8 * i, 40, 8 + 8 * i, 53) for i in range(12)], [s.pt(8 + 8 * i, 56, "r", 3) for i in range(12)], s.t(4, 70, "têtes vers l'eau", "r"))),

C("Biologie", "Nombre de reproduction R₀",
  "Nombre moyen de personnes contaminées par un malade dans une population sans défense. *Si R > 1, l'épidémie croît* ; "
  "il faut immuniser une part 1 − 1/R₀ pour l'arrêter.",
  lambda s: (s.pt(54, 8, "r", 3), [s.a(54, 10, 30 + 24 * i, 30, "r") for i in range(3)], [s.pt(30 + 24 * i, 32, "r", 3) for i in range(3)],
             [s.l(30 + 24 * i, 34, 22 + 24 * i + 8 * j, 52) for i in range(3) for j in range(3)], s.fo(66, "seuil : 1 − 1/R₀"))),
]
