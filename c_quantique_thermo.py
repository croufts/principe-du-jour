"""Cartes : physique quantique (25) et thermodynamique (25)."""
import math
import random

from schemas import C


def marche(n=70, graine=6):
    g = random.Random(graine)
    x, y, pts = 54.0, 36.0, []
    for _ in range(n):
        x = min(100, max(8, x + g.gauss(0, 3.5)))
        y = min(64, max(6, y + g.gauss(0, 3)))
        pts.append((x, y))
    return pts

CARTES = [
# ------------------------------------------------------------------ QUANTIQUE
C("Quantique", "Dualité onde-corpuscule",
  "Lumière et matière se comportent tantôt comme des ondes, tantôt comme des particules. Un électron a une longueur d'onde "
  "*λ = h/p* : c'est ce qu'exploite le microscope électronique.",
  lambda s: (s.onde(4, 50, 30, 10, 14), s.t(10, 46, "onde"), s.pt(80, 30, "r", 5), s.t(64, 46, "particule", "r"), s.fo(70, "λ = h / p"))),

C("Quantique", "Principe d'incertitude",
  "On ne peut connaître à la fois la position et la quantité de mouvement d'une particule avec une précision arbitraire : "
  "*Δx·Δp ≥ ħ/2.* Ce n'est pas un défaut de mesure mais une propriété de la nature.",
  lambda s: (s.f("exp(-x*x*3)", -3, 3, 0, 1.1, 4, 4, 48, 40, "r"), s.f("exp(-x*x/3)", -3, 3, 0, 1.1, 56, 4, 48, 40), s.t(18, 48, "Δx", "r"), s.t(72, 48, "Δp"),
             s.fo(70, "Δx·Δp ≥ ħ/2"))),

C("Quantique", "Équation de Schrödinger",
  "Elle décrit l'évolution de la *fonction d'onde* ψ, dont le carré donne la probabilité de présence : iħ ∂ψ/∂t = Ĥψ. "
  "Toute la chimie en découle, en principe.",
  lambda s: (s.fo(8, "iħ ∂ψ/∂t = Hψ"), s.f("sin(3*x)*exp(-x*x/4)", -5, 5, -1.1, 1.1, 4, 30, 100, 26), s.f("(sin(3*x)*exp(-x*x/4))**2", -5, 5, -1.1, 1.1, 4, 30, 100, 26, "r"),
             s.t(4, 66, "|ψ|² = probabilité", "r"))),

C("Quantique", "Superposition",
  "Un système quantique peut être dans *plusieurs états à la fois*, combinés en amplitudes. La mesure n'en révèle qu'un, "
  "au hasard : le chat de Schrödinger, mort et vivant avant qu'on ouvre la boîte.",
  lambda s: (s.r(20, 10, 88, 58), s.fo(26, "|0⟩ + |1⟩".replace("⟩", ">")), s.t(30, 62, "avant mesure"), s.tc(76, "mesure → 0 ou 1", "r"))),

C("Quantique", "Intrication",
  "Deux particules intriquées forment un seul système : mesurer l'une *fixe instantanément le résultat* de l'autre, "
  "même à des kilomètres. Sans pour autant transmettre de message.",
  lambda s: (s.pt(14, 30, "r", 5), s.pt(94, 30, "r", 5), s.tt(20, 30, 88, 30, "r"), s.t(4, 44, "↑ ici"), s.t(76, 44, "↓ là-bas"),
             s.tc(66, "corrélation parfaite"))),

C("Quantique", "Inégalités de Bell",
  "Aucune théorie à variables cachées locales ne peut reproduire toutes les corrélations quantiques : les expériences "
  "*violent les inégalités de Bell* (Nobel 2022 à Aspect, Clauser, Zeilinger).",
  lambda s: (s.barres([2, 2.83], 24, 6, 60, 54, ["k", "r"]), s.t(14, 64, "local ≤ 2"), s.t(36, 76, "quantique : 2√2", "r"))),

C("Quantique", "Exclusion de Pauli",
  "Deux fermions identiques (électrons) ne peuvent occuper *le même état quantique.* Les électrons s'empilent donc en couches : "
  "c'est l'origine du tableau périodique et de la solidité de la matière.",
  lambda s: ([s.l(24, 10 + 18 * k, 84, 10 + 18 * k) for k in range(4)], [s.t(40, 0 + 18 * k, "↑↓", "r" if k == 3 else "k", "b") for k in range(4)],
             s.t(4, 78, "2 électrons par case"))),

C("Quantique", "Le spin",
  "Les particules portent un moment cinétique intrinsèque, le spin, qui ne prend que *des valeurs discrètes* : ±ħ/2 pour "
  "l'électron. Il n'est pas une rotation réelle ; l'IRM le manipule.",
  lambda s: (s.c(30, 36, 12, "r"), s.a(30, 36, 30, 10, "r"), s.c(78, 36, 12), s.a(78, 36, 78, 62), s.t(14, 56, "+ħ/2", "r"), s.t(64, 2, "−ħ/2"))),

C("Quantique", "Quantification de l'énergie",
  "Un électron lié à un atome n'a accès qu'à des *niveaux discrets* : Eₙ = −13,6 eV/n² pour l'hydrogène. "
  "Les sauts entre niveaux produisent des raies de couleurs précises.",
  lambda s: (s.niveaux([0.08, 0.5, 0.72, 0.9], 20, 70, 4, 70, ["n=1", "n=2", "n=3", "n=4"]), s.a(40, 26, 40, 66, "r"), s.onde(46, 66, 44, 3, 6, "r"))),

C("Quantique", "Effet photoélectrique",
  "La lumière arrache des électrons à un métal seulement si *chaque photon* a assez d'énergie, hν > W, "
  "quelle que soit l'intensité. Einstein y gagna le Nobel en 1921.",
  lambda s: (s.r(4, 50, 104, 66, "k", "k"), s.onde(10, 40, 30, 3, 6, "r"), s.a(40, 36, 50, 48, "r"), s.a(54, 48, 76, 20), s.t(78, 10, "e⁻"),
             s.fo(78, "E = hν − W"))),

C("Quantique", "Rayonnement du corps noir",
  "La physique classique prédisait une énergie infinie dans l'ultraviolet. Planck résolut le problème en 1900 en supposant "
  "l'énergie échangée par *paquets E = hν* : naissance des quanta.",
  lambda s: (s.g([("x**3/(exp(x)-1)", "r"), "x*x*0.35"], 0.05, 9, 0, 1.6, "ν", "I"), s.t(34, 4, "classique"), s.t(60, 40, "Planck", "r"))),

C("Quantique", "Effet Zeeman",
  "Dans un champ magnétique, les raies spectrales *se dédoublent* car les niveaux d'énergie se séparent selon l'orientation "
  "du moment magnétique. On mesure ainsi le champ des taches solaires.",
  lambda s: (s.l(10, 36, 40, 36), s.t(12, 40, "B = 0"), s.l(64, 20, 100, 20, "r"), s.l(64, 36, 100, 36), s.l(64, 52, 100, 52, "r"),
             s.p([(40, 36), (64, 20)]), s.p([(40, 36), (64, 52)]), s.t(66, 60, "B > 0"))),

C("Quantique", "Fermions et bosons",
  "Les particules de spin demi-entier (fermions : électrons, quarks) *s'excluent* ; celles de spin entier (bosons : photons) "
  "*s'agglutinent* dans le même état. La matière d'un côté, les forces de l'autre.",
  lambda s: ([s.l(10, 10 + 16 * k, 44, 10 + 16 * k) for k in range(4)], [s.pt(27, 10 + 16 * k, "k", 3) for k in range(4)],
             [s.l(62, 10 + 16 * k, 98, 10 + 16 * k) for k in range(4)], [s.pt(68 + 6 * i, 58, "r", 3) for i in range(5)],
             s.t(8, 70, "fermions"), s.t(64, 70, "bosons", "r"))),

C("Quantique", "Condensat de Bose-Einstein",
  "Refroidis à quelques milliardièmes de kelvin, des atomes bosoniques tombent *tous dans le même état* : ils forment une "
  "seule onde de matière géante (prédit en 1925, obtenu en 1995).",
  lambda s: (s.f("exp(-x*x/8)", -6, 6, 0, 1.2, 4, 6, 48, 50), s.f("exp(-x*x*3)", -6, 6, 0, 1.2, 56, 6, 48, 50, "r", 2), s.t(10, 62, "chaud"), s.t(60, 62, "T ~ nK", "r"))),

C("Quantique", "Supraconductivité",
  "Sous une température critique, certains matériaux conduisent le courant *sans aucune résistance* et expulsent le champ "
  "magnétique : les électrons s'apparient en paires de Cooper.",
  lambda s: (s.g([("0 if x<3 else 0.2+0.1*x", "r")], 0, 10, 0, 1.3, "T", "R"), s.tt(35, 6, 35, 64), s.t(30, 66, "Tc"))),

C("Quantique", "Superfluidité",
  "Sous 2,17 K, l'hélium liquide *coule sans viscosité* : il remonte les parois et traverse des pores infimes. "
  "Un effet quantique visible à l'œil nu.",
  lambda s: (s.p([(30, 20), (30, 70), (78, 70), (78, 20)]), s.l(30, 50, 78, 50), s.l(28, 20, 28, 50, "r", 2), s.l(80, 20, 80, 50, "r", 2),
             s.a(26, 22, 26, 76, "r"), s.t(4, 80, "film qui grimpe", "r"))),

C("Quantique", "Effet Casimir",
  "Deux plaques métalliques très proches dans le vide *s'attirent* : entre elles, moins de modes de fluctuations quantiques "
  "du vide peuvent exister qu'à l'extérieur.",
  lambda s: (s.l(40, 6, 40, 70, "k", 3), s.l(68, 6, 68, 70, "k", 3), s.onde(4, 38, 30, 4, 6), s.onde(70, 104, 30, 4, 6), s.onde(42, 66, 50, 2, 12, "r"),
             s.a(30, 80, 38, 80, "r"), s.a(78, 80, 70, 80, "r"))),

C("Quantique", "Énergie de point zéro",
  "Un oscillateur quantique ne peut jamais être au repos complet : même à 0 K, il garde l'énergie *½ħω.* "
  "C'est pourquoi l'hélium reste liquide au zéro absolu sous pression ordinaire.",
  lambda s: (s.f("x*x", -3, 3, 0, 9, 10, 4, 88, 62), s.niveaux([0.06, 0.17, 0.28], 40, 68, 4, 66), s.l(40, 62, 68, 62, "r", 2), s.t(70, 56, "½ħω", "r"))),

C("Quantique", "Décohérence",
  "Un système quantique interagissant avec son environnement *perd ses superpositions* en un temps infime. "
  "Voilà pourquoi le monde macroscopique paraît classique.",
  lambda s: (s.f("cos(4*x)*exp(-x*0.6)", 0, 8, -1.1, 1.1, 4, 6, 100, 50, "r"), s.f("exp(-x*0.6)", 0, 8, -1.1, 1.1, 4, 6, 100, 50), s.l(4, 31, 104, 31),
             s.t(4, 66, "interférences effacées"))),

C("Quantique", "Mesure quantique",
  "La mesure donne une des valeurs possibles, *au hasard*, avec une probabilité égale au carré de l'amplitude (règle de Born). "
  "Juste après, le système est dans l'état mesuré.",
  lambda s: (s.barres([0.36, 0.64], 24, 6, 60, 46, ["k", "r"]), s.t(26, 54, "|a|²"), s.t(58, 54, "|b|²", "r"), s.tc(70, "Σ probabilités = 1"))),

C("Quantique", "Effet Zénon quantique",
  "Observer un système instable très souvent *l'empêche d'évoluer* : chaque mesure le ramène à l'état initial. "
  "Une marmite surveillée ne bout jamais, pour de vrai.",
  lambda s: (s.g(["1-exp(-x)", ("0.25*(1-exp(-x))", "r")], 0, 5, 0, 1.1, "t", "transition"), [s.l(6 + 10 * k, 60, 6 + 10 * k, 54, "r") for k in range(10)],
             s.t(60, 30, "mesures", "r"))),

C("Quantique", "Bandes d'énergie",
  "Dans un solide, les niveaux atomiques fusionnent en *bandes.* Si un écart (gap) sépare la bande pleine de la vide, "
  "c'est un isolant ; s'il est faible, un semi-conducteur.",
  lambda s: (s.r(6, 6, 32, 30), s.r(6, 40, 32, 64, "k", "k"), s.r(40, 6, 66, 20), s.r(40, 30, 66, 64, "k", "k"), s.r(74, 6, 100, 50, "r"), s.r(74, 36, 100, 64, "r", "r"),
             s.t(2, 70, "isolant"), s.t(40, 70, "semi."), s.t(76, 70, "métal", "r"))),

C("Quantique", "Particule dans une boîte",
  "Une particule confinée ne peut avoir que des énergies *Eₙ ~ n²/L².* Plus la boîte est petite, plus les niveaux s'écartent : "
  "la couleur des boîtes quantiques dépend de leur taille.",
  lambda s: (s.l(10, 6, 10, 70), s.l(98, 6, 98, 70), s.l(10, 70, 98, 70), s.f("sin(x)", 0, math.pi, -1.3, 1.3, 10, 50, 88, 20),
             s.f("sin(2*x)", 0, math.pi, -1.3, 1.3, 10, 28, 88, 20, "r"), s.f("sin(3*x)", 0, math.pi, -1.3, 1.3, 10, 6, 88, 20))),

C("Quantique", "Qubit",
  "Un bit quantique est une superposition de 0 et 1. Avec n qubits intriqués, on manipule *2ⁿ amplitudes à la fois* : "
  "certains calculs (factoriser, simuler des molécules) deviennent abordables.",
  lambda s: (s.c(40, 40, 30), s.el(40, 40, 30, 8), s.a(40, 40, 58, 18, "r"), s.t(36, 0, "|0>"), s.t(36, 72, "|1>"), s.t(76, 30, "2ⁿ", "r", "b"))),

C("Quantique", "Téléportation quantique",
  "Grâce à une paire intriquée et un message classique, on transfère *l'état quantique* d'une particule à une autre, "
  "à distance, sans le connaître. L'original est détruit, rien ne va plus vite que la lumière.",
  lambda s: (s.pt(10, 30, "r", 4), s.pt(40, 30), s.pt(96, 30), s.tt(40, 30, 96, 30), s.a(14, 52, 92, 52), s.t(30, 56, "bits classiques"),
             s.pt(96, 30, "r", 4), s.t(4, 74, "état transféré", "r"))),

# ------------------------------------------------------------------ THERMO
C("Thermo", "Premier principe",
  "L'énergie se conserve : la variation d'énergie interne d'un système est égale à la *chaleur reçue plus le travail reçu*, "
  "ΔU = Q + W. Aucune machine ne crée d'énergie.",
  lambda s: (s.r(30, 20, 78, 60), s.t(46, 34, "ΔU"), s.a(4, 30, 28, 30, "r"), s.t(4, 18, "Q", "r"), s.a(4, 52, 28, 52), s.t(4, 56, "W"),
             s.fo(76, "ΔU = Q + W"))),

C("Thermo", "Second principe",
  "L'entropie d'un système isolé *ne peut que croître.* La chaleur va spontanément du chaud vers le froid, "
  "jamais l'inverse sans dépense : c'est la flèche du temps.",
  lambda s: (s.r(4, 20, 50, 60, "r"), s.r(58, 20, 104, 60), s.t(16, 34, "chaud", "r"), s.t(70, 34, "froid"), s.a(40, 66, 68, 66, "r"),
             s.fo(78, "ΔS ≥ 0"))),

C("Thermo", "Troisième principe",
  "L'entropie d'un cristal parfait tend vers zéro au zéro absolu, et ce zéro (−273,15 °C) *ne peut jamais être atteint* "
  "en un nombre fini d'étapes.",
  lambda s: (s.g([("1-exp(-x)", "r")], 0, 5, 0, 1.05, "T", "S"), s.pt(6, 64, "r", 3), s.t(10, 66, "0 K", "r"))),

C("Thermo", "Rendement de Carnot",
  "Aucun moteur thermique fonctionnant entre deux températures ne peut dépasser le rendement *η = 1 − T_froid/T_chaud.* "
  "Une centrale à 600 K rejetant à 300 K plafonne à 50 %.",
  lambda s: (s.box(28, 2, 52, 16, "T chaud", "r", "r"), s.c(54, 40, 12), s.box(28, 62, 52, 16, "T froid"), s.a(54, 20, 54, 28, "r"), s.a(54, 52, 54, 60),
             s.a(66, 40, 92, 40), s.t(80, 28, "W"), s.fo(84, "η = 1 − Tf/Tc"))),

C("Thermo", "Entropie de Boltzmann",
  "L'entropie compte les arrangements microscopiques compatibles avec un état : *S = k·ln W.* "
  "Le désordre gagne parce qu'il correspond à beaucoup plus de configurations.",
  lambda s: (s.r(4, 10, 50, 50), [s.pt(10 + 6 * (i % 3), 16 + 6 * (i // 3), "k", 2) for i in range(9)], s.r(58, 10, 104, 50),
             [s.pt(62 + (i * 17 % 38), 14 + (i * 23 % 32), "r", 2) for i in range(9)], s.t(12, 54, "W petit"), s.t(64, 54, "W grand", "r"),
             s.fo(72, "S = k·ln W"))),

C("Thermo", "Distribution de Maxwell",
  "Dans un gaz, les molécules n'ont pas toutes la même vitesse : elles suivent une distribution qui *s'élargit et se décale* "
  "quand la température monte. À 20 °C, l'air file à ~500 m/s.",
  lambda s: (s.g(["x*x*exp(-x*x)*2.5", ("x*x*exp(-x*x/3)*0.9", "r")], 0, 5, 0, 1.1, "v", "f"), s.t(20, 4, "froid"), s.t(56, 26, "chaud", "r"))),

C("Thermo", "Facteur de Boltzmann",
  "À l'équilibre, la probabilité d'un état d'énergie E est proportionnelle à *e^(−E/kT).* "
  "L'atmosphère s'amincit avec l'altitude, les réactions accélèrent avec T.",
  lambda s: (s.g([("exp(-x)", "r")], 0, 5, 0, 1.05, "E", "P"), s.fo(78, "P ~ e^(−E/kT)"))),

C("Thermo", "Équipartition de l'énergie",
  "À l'équilibre, chaque degré de liberté quadratique reçoit en moyenne *½kT.* Un gaz monoatomique stocke 3/2 kT par atome. "
  "Son échec pour les solides froids annonçait la physique quantique.",
  lambda s: (s.a(30, 40, 54, 40), s.a(30, 40, 30, 16), s.a(30, 40, 16, 54), s.pt(30, 40, "r", 4), s.t(4, 66, "3 directions × ½kT"))),

C("Thermo", "Loi des gaz parfaits",
  "Pour un gaz dilué, *PV = nRT* : à température fixe, pression et volume varient en sens inverse (Boyle-Mariotte). "
  "Une mole occupe 24 L à 20 °C.",
  lambda s: (s.g([("1/x", "r"), "2/x"], 0.3, 5, 0, 4, "V", "P"), s.fo(78, "PV = nRT"))),

C("Thermo", "Effet Joule-Thomson",
  "Un gaz réel qui se détend à travers une vanne *se refroidit* (sous sa température d'inversion) : ses molécules s'éloignent "
  "contre leurs attractions. Base des réfrigérateurs et de la liquéfaction de l'air.",
  lambda s: (s.r(4, 26, 46, 50), s.r(46, 32, 54, 44, "k", "k"), s.r(54, 20, 104, 56, "r"), [s.pt(10 + 7 * (i % 5), 30 + 6 * (i // 5), "k", 1) for i in range(15)],
             [s.pt(60 + 9 * (i % 5), 26 + 10 * (i // 5), "r", 1) for i in range(12)], s.t(4, 62, "haute P"), s.t(58, 62, "froid", "r"))),

C("Thermo", "Pompe à chaleur",
  "Elle *déplace* de la chaleur du froid vers le chaud grâce à un travail : pour 1 kWh électrique, elle peut fournir "
  "3 à 4 kWh de chaleur. Le froid dehors réchauffe la maison.",
  lambda s: (s.box(0, 30, 38, 16, "dehors"), s.c(54, 38, 10), s.box(70, 30, 38, 16, "maison", "r", "r"), s.a(39, 38, 44, 38), s.a(64, 38, 69, 38, "r"),
             s.a(54, 66, 54, 50), s.t(40, 70, "1 kWh"), s.t(70, 56, "3–4 kWh", "r"))),

C("Thermo", "Loi de Fourier",
  "Le flux de chaleur à travers un matériau est *proportionnel au gradient de température* : φ = −λ·grad T. "
  "Le cuivre conduit 10 000 fois mieux que le polystyrène.",
  lambda s: (s.r(30, 10, 78, 60), s.t(4, 30, "chaud", "r"), s.t(82, 30, "froid"), [s.a(34, 18 + 12 * k, 74, 18 + 12 * k, "r") for k in range(4)],
             s.fo(76, "φ = −λ·dT/dx"))),

C("Thermo", "Loi de Stefan-Boltzmann",
  "Un corps chaud rayonne une puissance proportionnelle à la *puissance quatre* de sa température : P = σT⁴. "
  "Doubler la température multiplie le rayonnement par 16.",
  lambda s: (s.g([("x**4", "r")], 0, 2, 0, 16, "T", "P"), s.fo(78, "P = σ·S·T⁴"))),

C("Thermo", "Loi de Wien",
  "Le pic d'émission d'un corps chaud se déplace vers les courtes longueurs d'onde quand il chauffe : *λ_max·T ≈ 2,9 mm·K.* "
  "Le Soleil (5800 K) culmine dans le vert-jaune.",
  lambda s: (s.g([("1/(x**5*(exp(1/x)-1))", "r"), "5/(x**5*(exp(1.6/x)-1))"], 0.08, 1.2, 0, 22, "λ", "I"), s.fo(78, "λ_max·T ≈ 2,9 mm·K"))),

C("Thermo", "Cellules de Bénard",
  "Chauffé par le dessous, un fluide se met à tourner en *cellules de convection* régulières quand l'écart de température "
  "dépasse un seuil. L'ordre naît d'un flux d'énergie.",
  lambda s: (s.r(4, 10, 104, 60), s.r(4, 60, 104, 66, "r", "r"), [s.arc(16 + 25 * k, 35, 10, 0, 360) for k in range(4)],
             [s.a(16 + 25 * k + 10, 35, 16 + 25 * k + 10, 30) for k in range(4)], s.t(4, 72, "chauffé par dessous", "r"))),

C("Thermo", "Chaleur latente",
  "Pendant un changement d'état, la chaleur fournie *ne fait pas monter la température* : elle sert à casser les liaisons. "
  "Fondre de la glace demande autant que chauffer l'eau de 0 à 80 °C.",
  lambda s: (s.g(["0.1+0.6*x if x<0.5 else (0.4 if x<2 else (0.4+0.15*(x-2) if x<4 else 0.7))"], 0, 5, 0, 1, "chaleur", "T"),
             s.l(25, 40, 44, 40, "r", 2), s.l(83, 22, 102, 22, "r", 2), s.t(26, 44, "fusion", "r"), s.t(76, 26, "ébull.", "r"))),

C("Thermo", "Mouvement brownien",
  "Un grain de pollen dans l'eau s'agite au hasard sous les chocs des molécules. Einstein (1905) relia ce mouvement au "
  "nombre d'Avogadro : *preuve de l'existence des atomes.*",
  lambda s: (s.p(marche(), "r"),
             s.fo(78, "⟨x²⟩ = 2Dt".replace("⟨", "<").replace("⟩", ">")))),

C("Thermo", "Flèche du temps",
  "Les lois microscopiques sont réversibles, mais un œuf cassé ne se recompose pas : les états désordonnés sont "
  "*incomparablement plus nombreux.* Le passé est l'état de basse entropie.",
  lambda s: (s.el(24, 34, 10, 14), s.a(40, 34, 64, 34, "r"), [s.p([(70 + 8 * k, 44), (74 + 8 * k, 36), (78 + 8 * k, 44)]) for k in range(4)],
             s.t(66, 54, "S ↑", "r", "b"))),

C("Thermo", "Structures dissipatives",
  "Un système traversé par un flux d'énergie peut *s'auto-organiser* loin de l'équilibre (tourbillons, réactions oscillantes, "
  "vie) en exportant de l'entropie. Prigogine, Nobel 1977.",
  lambda s: (s.a(4, 40, 30, 40, "r"), s.c(54, 40, 18), s.arc(54, 40, 10, 0, 300), s.a(74, 40, 104, 40), s.t(4, 26, "énergie", "r"), s.t(76, 26, "entropie"))),

C("Thermo", "Cycle de Beau de Rochas",
  "Le moteur à essence suit quatre temps : admission, compression, explosion, échappement. Son rendement théorique "
  "croît avec le *taux de compression* : η = 1 − 1/r^(γ−1).",
  lambda s: (s.axes(6, 4, 96, 60, "V", "P"), s.p([(x, 66 - 42 * (20 / x) ** 1.2) for x in range(20, 91, 5)]), s.l(20, 24, 20, 10, "r", 2), s.p([(x, 66 - 56 * (20 / x) ** 1.2) for x in range(20, 91, 5)], "r"), s.l(90, 57, 90, 59), s.t(24, 4, "explosion", "r"),
             s.fo(78, "η = 1 − 1/r^(γ−1)"))),

C("Thermo", "Opalescence critique",
  "Près du point critique, les fluctuations de densité deviennent *gigantesques* : un fluide transparent devient laiteux "
  "en diffusant toute la lumière.",
  lambda s: (s.r(30, 6, 78, 70), [s.c(x, y, r, "r" if i % 2 else "k") for i, (x, y, r) in enumerate([(lambda g: [(g.randint(36, 72), g.randint(12, 64), g.randint(1, 5)) for _ in range(30)])(random.Random(5))][0])])),

C("Thermo", "Universalité",
  "Près d'une transition de phase, des systèmes très différents (aimant, fluide, alliage) suivent *les mêmes exposants* : "
  "seuls la dimension et la symétrie comptent.",
  lambda s: (s.g([("(1-x)**0.33 if x<1 else 0", "r")], 0, 1.3, 0, 1.1, "T/Tc", "ordre"), s.t(54, 10, "β ≈ 1/3", "r"))),

C("Thermo", "Pression osmotique",
  "Une solution séparée de l'eau pure par une membrane exerce une pression *π = cRT*, comme un gaz. "
  "Elle fait monter la sève et éclater les cellules dans l'eau pure.",
  lambda s: (s.p([(20, 10), (20, 70), (88, 70), (88, 10)]), s.l(54, 30, 54, 70, "k"), s.tt(54, 30, 54, 70, "r"), s.l(20, 50, 54, 50), s.l(54, 34, 88, 34, "r"),
             s.aa(92, 34, 92, 50), s.t(94, 38, "π"), s.fo(80, "π = cRT"))),

C("Thermo", "Gaz de van der Waals",
  "Un gaz réel corrige PV = nRT par le *volume propre* des molécules (b) et leur *attraction* (a) : "
  "(P + a/V²)(V − b) = RT. Cette équation prédit la liquéfaction.",
  lambda s: (s.g([("1/(x-0.3)-1.2/(x*x)+0.5", "r"), "1.4/x"], 0.45, 4, 0, 2.5, "V", "P"), s.fo(74, "(P + a/V²)·"), s.fo(86, "(V − b) = RT"))),

C("Thermo", "Refroidissement laser",
  "Un atome qui avance vers un laser légèrement trop « rouge » absorbe des photons qui le *freinent* (effet Doppler). "
  "On refroidit ainsi des gaz au millionième de kelvin.",
  lambda s: (s.onde(4, 40, 30, 3, 7, "r"), s.onde(68, 104, 30, 3, 7, "r"), s.pt(54, 30, "k", 5), s.a(58, 44, 70, 44), s.a(66, 52, 56, 52, "r"),
             s.t(4, 62, "freinage par photons", "r"))),
]
