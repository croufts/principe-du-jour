"""Cartes : physique, optique, électricité (70)."""
from schemas import C

CARTES = [
# ------------------------------------------------------------------ PHYSIQUE
C("Physique", "Principe de moindre action",
  "Entre deux instants, un système suit le chemin qui rend *l'action stationnaire* (intégrale de T − V). "
  "Toute la mécanique, l'optique et la physique quantique en découlent.",
  lambda s: (s.pt(10, 70), s.pt(98, 20), s.t(2, 72, "A"), s.t(99, 22, "B"),
             s.f("30+50*x/88+18*sin(pi*x/88)", 0, 88, 0, 100, 10, 0, 88, 100, "r", 2),
             s.f("30+50*x/88-16*sin(pi*x/88)", 0, 88, 0, 100, 10, 0, 88, 100),
             s.f("30+50*x/88+36*sin(pi*x/88)", 0, 88, 0, 100, 10, 0, 88, 100),
             s.tc(82, "δS = 0", "r", "b"))),

C("Physique", "Dilatation du temps",
  "Une horloge en mouvement bat *plus lentement* vue d'un observateur fixe : Δt = γ·Δt₀. "
  "Les muons cosmiques atteignent le sol grâce à cet effet, et le GPS doit le corriger.",
  lambda s: (s.g([("1/sqrt(1-x*x)", "r")], 0, 0.97, 0, 5, "v/c", "γ"),
             s.t(10, 70, "0"), s.t(92, 70, "1"), s.fo(82, "γ = 1/√(1−v²/c²)"))),

C("Physique", "Équivalence masse-énergie",
  "La masse est une forme d'énergie : *E = mc²*. Dans un noyau, la masse des nucléons liés est inférieure "
  "à leur somme : ce *défaut de masse* est l'énergie de liaison.",
  lambda s: (s.tc(8, "E = mc²", "r", "g"), s.c(30, 55, 12), s.t(25, 49, "m"), s.a(46, 55, 62, 55, "r"),
             s.onde(66, 102, 55, 5, 9, "r"), s.tc(80, "1 g ≈ 9·10¹³ J"))),

C("Physique", "Principe d'équivalence",
  "Dans une cabine fermée, impossible de distinguer *gravité et accélération.* "
  "Einstein en a déduit que la gravitation est une courbure de l'espace-temps.",
  lambda s: (s.r(8, 10, 46, 70), s.r(62, 10, 100, 70), s.pt(27, 50, "r", 4), s.pt(81, 50, "r", 4),
             s.a(27, 56, 27, 68), s.a(81, 68, 81, 56, "r"), s.t(14, 74, "Terre g"), s.t(66, 74, "fusée a", "r"),
             s.tc(88, "même ressenti"))),

C("Physique", "Effet Doppler",
  "Une source qui approche émet des ondes *compressées* (plus aiguës), qui s'éloigne, des ondes étirées (plus graves). "
  "Radars, échographie et décalage vers le rouge des galaxies.",
  lambda s: ([s.c(64 - 5 * k, 42, 6 + 8 * k) for k in range(5)], s.pt(68, 42, "r", 3), s.a(70, 42, 84, 42, "r"),
             s.t(86, 18, "aigu", "r"), s.t(0, 70, "grave"), s.tc(88, "f' = f·c/(c − v)"))),

C("Physique", "Résonance",
  "Un oscillateur forcé à sa *fréquence propre* répond avec une amplitude démesurée, limitée seulement par "
  "l'amortissement. Ponts, verres brisés, IRM, circuits radio.",
  lambda s: (s.g([("1/sqrt((1-x*x)**2+(0.1*x)**2)", "r"), "1/sqrt((1-x*x)**2+(0.5*x)**2)"], 0, 2.2, 0, 10, "ω/ω₀", "A"),
             s.tt(50, 6, 50, 64), s.t(46, 66, "1"), s.t(58, 16, "faible", "r"), s.t(58, 26, "amort.", "r"))),

C("Physique", "Théorème de Bernoulli",
  "Le long d'un écoulement, *P + ½ρv² + ρgz est constant.* Là où le fluide accélère, sa pression baisse : "
  "rétrécissement d'un tuyau, effet Venturi, portance partielle.",
  lambda s: (s.p([(2, 20), (36, 20), (54, 34), (72, 34), (90, 20), (106, 20)]),
             s.p([(2, 70), (36, 70), (54, 56), (72, 56), (90, 70), (106, 70)]),
             s.a(8, 45, 26, 45), s.a(52, 45, 76, 45, "r"), s.t(2, 74, "lent"), s.t(2, 84, "P forte"),
             s.t(52, 74, "rapide", "r"), s.t(52, 84, "P faible", "r"))),

C("Physique", "Nombre de Reynolds",
  "Re = ρvL/η compare inertie et viscosité. *Petit Re* : écoulement laminaire et ordonné ; "
  "*grand Re* (au-delà de ~2000 dans un tuyau) : turbulence.",
  lambda s: ([s.l(4, 12 + 6 * k, 50, 12 + 6 * k) for k in range(5)],
             [s.f(f"{88-6*k}+3*sin(x*0.9+{k})*sin(x*0.3*{k+1})", 0, 50, 0, 100, 56, 0, 50, 100, "r") for k in range(5)],
             s.t(4, 44, "laminaire"), s.t(58, 44, "turbulent", "r"), s.fo(66, "Re = ρvL/η"))),

C("Physique", "Force de Coriolis",
  "Dans un repère en rotation, un objet en mouvement semble *dévié* : vers la droite dans l'hémisphère Nord. "
  "Elle organise les cyclones et les grands courants.",
  lambda s: (s.c(54, 45, 38), s.pt(54, 45), s.a(54, 45, 54, 10, "k"),
             s.p([(54 + 0.025 * t * t, 45 - t) for t in range(0, 35)], "r", 2), s.arc(54, 45, 44, 200, 250),
             s.t(4, 86, "Ω : rotation"), s.t(62, 10, "dévié", "r"))),

C("Physique", "Moment cinétique",
  "Sans couple extérieur, *L = Iω reste constant.* La patineuse qui replie les bras réduit son moment d'inertie "
  "et tourne plus vite ; idem pour une étoile qui s'effondre en pulsar.",
  lambda s: (s.pt(28, 30, "k", 4), s.l(28, 34, 28, 60), s.l(8, 40, 48, 40), s.arc(28, 45, 22, 200, 340),
             s.pt(80, 30, "k", 4), s.l(80, 34, 80, 60), s.l(74, 40, 86, 40), s.arc(80, 45, 10, 180, 520, ),
             s.t(14, 66, "ω lent"), s.t(68, 66, "ω rapide", "r"), s.fo(82, "L = I·ω"))),

C("Physique", "Oscillateur harmonique",
  "Une force de rappel *proportionnelle à l'écart* (F = −kx) donne une oscillation sinusoïdale de période "
  "indépendante de l'amplitude. Modèle de presque toute vibration.",
  lambda s: (s.r(0, 10, 4, 40, "k", "k"), s.ressort(4, 25, 50), s.r(50, 16, 66, 34, "k", "r"),
             s.onde(6, 104, 66, 12, 48), s.l(6, 66, 104, 66), s.fo(84, "T = 2π√(m/k)"))),

C("Physique", "Isochronisme du pendule",
  "Pour de petites oscillations, la période d'un pendule ne dépend *ni de la masse ni de l'amplitude* : "
  "T = 2π√(L/g). Galilée l'a vu dans une cathédrale ; Huygens en a fait l'horloge.",
  lambda s: (s.l(20, 4, 88, 4), s.l(54, 4, 54, 66), s.tt(54, 4, 34, 62), s.tt(54, 4, 74, 62), s.l(54, 4, 70, 62, "r"),
             s.pt(70, 62, "r", 5), s.arc(54, 4, 58, 60, 120), s.t(56, 30, "L"), s.fo(80, "T = 2π√(L/g)"))),

C("Physique", "Chaos déterministe",
  "Des lois parfaitement déterministes peuvent amplifier *exponentiellement* une infime différence initiale : "
  "prévoir devient impossible à long terme. Météo, double pendule.",
  lambda s: (s.f("30*sin(x)*exp(0.05*x)*0+18*sin(x+0.0*x*x)", 0, 25, -40, 40, 4, 4, 100, 60),
             s.f("18*sin(x+0.004*x*x*x)", 0, 25, -40, 40, 4, 4, 100, 60, "r"), s.l(4, 34, 104, 34),
             s.tc(70, "écart initial 0,001 %"), s.tc(82, "→ trajectoires opposées", "r"))),

C("Physique", "Loi de Hooke",
  "L'allongement d'un solide est *proportionnel à la force* tant qu'on reste dans le domaine élastique : "
  "F = kΔL, ou σ = Eε. Au-delà, déformation plastique puis rupture.",
  lambda s: (s.axes(8, 6, 92, 58, "ε", "σ"), s.p([(8, 64), (44, 20)], "r", 2), s.f("0", 0, 1, 0, 1, 44, 20, 1, 1),
             s.p([(44, 20), (60, 14), (80, 12), (92, 18)]), s.pt(92, 18), s.t(14, 30, "élastique", "r"),
             s.t(56, 26, "plastique"), s.fo(80, "σ = E·ε"))),

C("Physique", "Poussée d'Archimède",
  "Tout corps plongé dans un fluide subit une poussée vers le haut égale au *poids du fluide déplacé.* "
  "Un objet flotte si sa masse volumique est inférieure à celle du fluide.",
  lambda s: (s.p([(4, 30), (104, 30)]), [s.onde(4, 104, 30, 1.5, 12) for _ in [0]], s.r(36, 20, 72, 56, "k"),
             s.a(54, 56, 54, 88, "k"), s.a(54, 60, 54, 6, "r"), s.t(58, 8, "poussée", "r"), s.t(58, 80, "poids"),
             s.p([(4, 30), (4, 96), (104, 96), (104, 30)]))),

C("Physique", "Tension superficielle",
  "Les molécules en surface ont moins de voisines qu'en volume : la surface *coûte de l'énergie* et tend à "
  "se réduire. Gouttes sphériques, insectes qui marchent sur l'eau.",
  lambda s: (s.l(4, 30, 104, 30), [s.pt(14 + 20 * i, 30, "r", 3) for i in range(5)], [s.pt(14 + 20 * i, 62) for i in range(5)],
             [s.a(14 + 20 * i, 34, 14 + 20 * i, 44, "r") for i in range(5)],
             [s.a(14 + 20 * i, 62, 14 + 20 * i + d, 62 + e) for i in range(5) for d, e in ((8, 0), (-8, 0), (0, 8), (0, -8))],
             s.t(4, 80, "surface : bilan non nul", "r"))),

C("Physique", "Effet Magnus",
  "Une balle qui tourne entraîne l'air d'un côté et le freine de l'autre : la différence de pression crée une "
  "*force perpendiculaire* à sa trajectoire. Coups francs brossés, lift au tennis.",
  lambda s: (s.c(54, 44, 16), s.arc(54, 44, 22, 200, 340, "r"), s.a(70, 30, 74, 34, "r"),
             s.a(4, 20, 30, 20), s.a(4, 68, 30, 68), s.a(54, 26, 54, 6, "r"), s.t(58, 4, "F", "r"),
             s.t(4, 8, "air accéléré"), s.t(4, 74, "air freiné"))),

C("Physique", "Ondes stationnaires",
  "Une onde réfléchie interfère avec l'onde incidente : apparaissent des *nœuds* immobiles et des ventres. "
  "Seules certaines fréquences tiennent : les notes d'une corde.",
  lambda s: (s.f("sin(x)", 0, 3 * 3.1416, -1.4, 1.4, 4, 10, 100, 50, "r"), s.f("-sin(x)", 0, 3 * 3.1416, -1.4, 1.4, 4, 10, 100, 50),
             s.l(4, 35, 104, 35), [s.pt(4 + 100 * k / 3, 35, "k", 2) for k in range(4)], s.t(30, 50, "nœud"),
             s.fo(70, "L = n·λ/2"))),

C("Physique", "Battements",
  "Deux sons de fréquences proches s'additionnent en un son dont l'intensité *pulse à la fréquence |f₁ − f₂|.* "
  "Les musiciens s'en servent pour s'accorder.",
  lambda s: (s.f("sin(10*x)*cos(x)", 0, 6.28, -1.3, 1.3, 4, 6, 100, 50), s.f("cos(x)", 0, 6.28, -1.3, 1.3, 4, 6, 100, 50, "r"),
             s.f("-cos(x)", 0, 6.28, -1.3, 1.3, 4, 6, 100, 50, "r"), s.fo(70, "f_batt = |f₁ − f₂|"))),

C("Physique", "Paradoxe des jumeaux",
  "Le jumeau qui fait l'aller-retour vers une étoile revient *plus jeune* que celui resté sur Terre. "
  "Pas de symétrie : c'est lui qui a changé de référentiel au demi-tour.",
  lambda s: (s.axes(10, 4, 90, 74, "x", "t"), s.l(16, 78, 16, 6), s.p([(16, 78), (70, 42), (16, 6)], "r", 2),
             s.t(20, 60, "Terre"), s.t(60, 30, "voyage", "r"), s.tc(86, "τ voyage < τ Terre", "r"))),

C("Physique", "Contraction des longueurs",
  "Un objet en mouvement est *plus court* dans sa direction de déplacement, d'un facteur γ, pour un "
  "observateur fixe. Effet réel mais seulement sensible près de la vitesse de la lumière.",
  lambda s: (s.r(8, 12, 100, 30), s.t(40, 16, "L₀"), s.r(30, 46, 78, 64, "r"), s.t(48, 50, "L", "r"),
             s.a(82, 55, 100, 55, "r"), s.fo(80, "L = L₀/γ"))),

C("Physique", "Ondes gravitationnelles",
  "Des masses accélérées émettent des *rides de l'espace-temps* se propageant à la vitesse de la lumière. "
  "Détectées en 2015 par LIGO, issues de deux trous noirs fusionnant.",
  lambda s: ([s.c(54, 40, r) for r in (14, 22, 30, 38)], s.pt(48, 40, "r", 4), s.pt(60, 40, "r", 4),
             s.f("sin(x*x*0.6)*exp(0.12*x)/4", 0, 8, -2, 2, 4, 76, 100, 22, "r"), s.t(4, 66, "signal :"))),

C("Physique", "Loi de Poiseuille",
  "Le débit d'un fluide visqueux dans un tube varie comme la *puissance 4 du rayon* : Q ~ r⁴ΔP/ηL. "
  "Une artère rétrécie de moitié laisse passer 16 fois moins de sang.",
  lambda s: (s.l(4, 14, 104, 14), s.l(4, 62, 104, 62), s.f("1-(x*x)", -1, 1, 0, 1, 20, 14, 60, 48, "r"),
             [s.a(20, y, 20 + 54 * (1 - ((y - 38) / 24) ** 2), y, "r") for y in (22, 30, 38, 46, 54)],
             s.fo(78, "Q ~ r⁴ ΔP / ηL"))),

C("Physique", "Théorème de Torricelli",
  "Un liquide sort d'un orifice à la vitesse qu'il aurait en *tombant librement* de la hauteur de la surface : "
  "v = √(2gh). Un récipient se vide de plus en plus lentement.",
  lambda s: (s.p([(10, 10), (10, 70), (60, 70), (60, 10)]), s.l(10, 22, 60, 22), s.aa(66, 22, 66, 58),
             s.t(70, 34, "h"), s.p([(60 + t, 58 + 0.012 * t * t) for t in range(0, 40)], "r", 2), s.fo(84, "v = √(2gh)"))),

C("Physique", "Loi carré-cube",
  "Doubler la taille multiplie les surfaces par 4 mais les volumes (et les masses) par 8. "
  "D'où la *limite de taille* des animaux, des arbres et des structures.",
  lambda s: (s.r(8, 52, 26, 70), s.r(40, 34, 76, 70, "r"), s.t(8, 74, "×1"), s.t(40, 74, "×2", "r"),
             s.t(4, 86, "surface ×4, masse ×8", "r"))),

C("Physique", "Théorème Π de Buckingham",
  "Toute loi physique peut s'écrire avec des *nombres sans dimension.* L'analyse des unités suffit souvent "
  "à deviner une loi, comme T ~ √(L/g) pour le pendule.",
  lambda s: (s.tc(6, "[L] = m   [g] = m·s⁻²"), s.a(54, 22, 54, 34), s.tc(38, "T ~ √(L/g)", "r", "b"),
             s.tc(60, "Re, Ma, Pr… sans unité"))),

C("Physique", "Brisure de symétrie",
  "Des lois symétriques peuvent mener à un état qui ne l'est pas : une bille au sommet d'un *chapeau mexicain* "
  "finit dans un creux. Aimants, cristaux, boson de Higgs.",
  lambda s: (s.f("0.00004*(x*x-900)**2", -45, 45, -2, 36, 4, 6, 100, 60), s.pt(54, 8, "k", 3), s.pt(21, 58, "r", 4),
             s.a(50, 12, 25, 52, "r"), s.t(60, 2, "instable"), s.t(4, 74, "état choisi", "r"))),

C("Physique", "Mécanisme de Higgs",
  "Les particules acquièrent leur masse en interagissant avec le *champ de Higgs* qui baigne l'univers : "
  "plus le couplage est fort, plus elles sont lourdes. Boson découvert au CERN en 2012.",
  lambda s: ([s.pt(8 + 14 * i, 10 + 14 * j, "k", 1) for i in range(8) for j in range(5)], s.a(4, 80, 40, 80),
             s.pt(44, 80, "k", 3), s.t(4, 88, "photon : rien"), s.a(60, 76, 76, 76, "r"), s.pt(84, 76, "r", 6),
             s.t(60, 88, "lourd", "r"))),

C("Physique", "Les quatre interactions",
  "Gravitation, électromagnétisme, interaction faible (radioactivité β) et forte (cohésion des noyaux) : "
  "*quatre forces* suffisent à décrire toute la matière connue.",
  lambda s: (s.box(2, 4, 50, 18, "gravité"), s.box(56, 4, 50, 18, "élec.-mag."), s.box(2, 30, 50, 18, "faible", "r", "r"),
             s.box(56, 30, 50, 18, "forte", "r", "r"), s.tc(58, "intensité relative :"), s.tc(70, "forte 1 · EM 10⁻²"),
             s.tc(80, "faible 10⁻⁶ · grav. 10⁻³⁹"))),

C("Physique", "Décroissance radioactive",
  "Chaque noyau instable a une probabilité constante de se désintégrer : le nombre restant *décroît "
  "exponentiellement.* Après chaque demi-vie, il en reste la moitié.",
  lambda s: (s.g([("exp(-0.693*x)", "r")], 0, 5, 0, 1.05, "t", "N"), s.tt(6, 35, 25, 35), s.tt(25, 35, 25, 64),
             s.t(20, 66, "t½"), s.fo(80, "N = N₀·e^(−λt)"))),

C("Physique", "Fission nucléaire",
  "Un neutron casse un noyau lourd (uranium 235) en deux fragments et 2 ou 3 neutrons, avec 200 MeV libérés. "
  "Ces neutrons entretiennent une *réaction en chaîne.*",
  lambda s: (s.pt(6, 40, "k", 2), s.a(10, 40, 26, 40), s.c(38, 40, 10, "r"), s.t(32, 34, "U", "r"),
             s.a(48, 34, 62, 22), s.a(48, 46, 62, 58), s.c(70, 18, 7), s.c(70, 62, 7),
             [s.a(50, 40, 90, y, "r") for y in (30, 40, 50)], s.tc(80, "1 n → 2 à 3 n"))),

C("Physique", "Courbe d'Aston",
  "L'énergie de liaison par nucléon culmine vers le *fer 56.* Fusionner des noyaux légers ou fissionner des "
  "lourds rapproche du sommet : les deux libèrent de l'énergie.",
  lambda s: (s.axes(6, 6, 96, 58, "A", "B/A"), s.f("8.8*(1-exp(-x/9))-0.012*max(0,x-56)", 1, 240, 0, 10, 6, 6, 96, 58, "k", 2),
             s.pt(27, 15, "r", 3), s.t(24, 18, "Fe", "r"), s.a(12, 46, 22, 30, "r"), s.a(96, 28, 70, 20, "r"),
             s.t(6, 74, "fusion →   ← fission"))),

C("Physique", "Cavitation",
  "Quand la pression d'un liquide chute sous sa pression de vapeur, des *bulles se forment* puis implosent "
  "violemment, érodant les hélices. La crevette-pistolet s'en sert pour chasser.",
  lambda s: (s.p([(4, 40), (30, 40), (44, 30), (60, 30), (74, 40), (104, 40)]), [s.c(48 + 6 * i, 36 + (i % 2) * 2, 2, "r") for i in range(3)],
             s.a(80, 36, 100, 36), s.t(4, 50, "P < P_vap → bulles", "r"), s.t(4, 64, "implosion : choc"))),

C("Physique", "Cône de Mach",
  "Un objet plus rapide que le son dépasse ses propres ondes, qui s'accumulent en un *cône de choc* "
  "de demi-angle sin α = c/v : c'est le bang supersonique.",
  lambda s: ([s.c(90 - 20 * k, 40, 6 + 9 * k) for k in range(4)], s.pt(96, 40, "r", 3),
             s.l(96, 40, 10, 6, "r"), s.l(96, 40, 10, 74, "r"), s.fo(84, "sin α = c/v"))),

C("Physique", "Effet Leidenfrost",
  "Sur une plaque très chaude, une goutte *lévite sur un coussin de vapeur* qui l'isole : elle s'évapore bien "
  "plus lentement qu'à température plus basse.",
  lambda s: (s.r(4, 60, 104, 70, "k", "r"), s.el(54, 42, 22, 12), s.tt(30, 56, 78, 56, "r"),
             [s.a(40 + 10 * i, 58, 34 + 14 * i, 54) for i in range(4)], s.t(4, 74, "> 200 °C", "r"), s.t(4, 86, "coussin de vapeur"))),

C("Physique", "Principe de superposition",
  "Dans un système linéaire, la réponse à plusieurs causes est la *somme des réponses* à chacune. "
  "Les ondes se croisent sans se gêner puis repartent intactes.",
  lambda s: (s.f("exp(-((x-3)**2)*2)", 0, 10, -0.2, 2.2, 4, 4, 100, 26), s.f("exp(-((x-7)**2)*2)", 0, 10, -0.2, 2.2, 4, 4, 100, 26),
             s.f("exp(-((x-5)**2)*2)*2", 0, 10, -0.2, 2.2, 4, 40, 100, 26, "r"), s.t(4, 72, "les amplitudes s'ajoutent"))),

C("Physique", "Stabilité d'un équilibre",
  "Un équilibre est *stable* si l'énergie potentielle y est minimale (la bille revient), instable si "
  "elle est maximale. Toute la chimie des conformations en dépend.",
  lambda s: (s.f("sin(x)", 0, 6.28, -1.3, 1.3, 4, 10, 100, 50), s.pt(30, 25, "r", 4), s.pt(79, 51, "k", 4),
             s.t(10, 2, "instable", "r"), s.t(70, 64, "stable"))),

C("Physique", "Précession du gyroscope",
  "Une toupie qui penche ne tombe pas : le couple du poids fait *tourner son axe* autour de la verticale. "
  "L'axe de la Terre précesse ainsi en 26 000 ans.",
  lambda s: (s.l(40, 80, 70, 24, "k", 2), s.el(70, 24, 14, 5), s.tt(40, 80, 40, 10), s.el(40, 18, 30, 6, "r"),
             s.a(60, 14, 68, 13, "r"), s.t(4, 88, "axe : précession", "r"))),

C("Physique", "Équation de Tsiolkovski",
  "Une fusée gagne une vitesse Δv = vₑ·ln(m₀/m_f) : le gain est *logarithmique* en masse de carburant, "
  "d'où les fusées à étages qui larguent leur masse vide.",
  lambda s: (s.p([(66, 64), (66, 22), (78, 6), (90, 22), (90, 64)]), s.l(66, 64, 90, 64), s.l(66, 40, 90, 40),
             s.p([(70, 66), (78, 86), (86, 66)], "r"), s.t(2, 20, "Δv =", "r", "b"), s.t(2, 34, "vₑ·ln(m₀/m_f)", "r"),
             s.t(2, 60, "étage largué →"))),

C("Physique", "Loi de Stokes",
  "Une petite sphère en chute dans un fluide visqueux atteint une *vitesse limite* proportionnelle au carré "
  "de son rayon. Sédimentation, gouttes de brouillard, expérience de Millikan.",
  lambda s: (s.c(54, 30, 8), s.a(54, 40, 54, 66), s.a(54, 20, 54, 4, "r"), s.t(60, 56, "poids"), s.t(60, 4, "6πηrv", "r"),
             s.fo(80, "v_lim ~ r²"))),

# ------------------------------------------------------------------ OPTIQUE
C("Optique", "Loi de Snell-Descartes",
  "En passant d'un milieu à un autre, la lumière change de direction : *n₁ sin i₁ = n₂ sin i₂.* "
  "C'est la réfraction qui fait paraître brisé un bâton dans l'eau.",
  lambda s: (s.l(4, 42, 104, 42), s.tt(54, 4, 54, 90), s.l(24, 8, 54, 42, "k", 2), s.l(54, 42, 70, 90, "r", 2),
             s.t(4, 30, "n₁"), s.t(4, 50, "n₂ > n₁"), s.fo(92, "n₁sin i₁ = n₂sin i₂"))),

C("Optique", "Réflexion totale",
  "Au-delà d'un angle critique, la lumière qui sort d'un milieu plus réfringent est *entièrement réfléchie.* "
  "Elle reste piégée dans une fibre optique sur des milliers de kilomètres.",
  lambda s: (s.l(4, 20, 104, 20), s.l(4, 60, 104, 60), s.p([(4, 50), (24, 20), (44, 60), (64, 20), (84, 60), (104, 30)], "r", 2),
             s.t(4, 66, "cœur n élevé"), s.fo(82, "sin θc = n₂/n₁"))),

C("Optique", "Principe de Fermat",
  "La lumière emprunte le chemin de *durée stationnaire* (souvent minimale). Comme un sauveteur qui court "
  "plus sur la plage que dans l'eau : la réfraction en découle.",
  lambda s: (s.l(4, 46, 104, 46), s.pt(14, 10), s.pt(94, 86), s.p([(14, 10), (66, 46), (94, 86)], "r", 2),
             s.tt(14, 10, 94, 86), s.t(60, 30, "plage", "k"), s.t(60, 40, "(rapide)"), s.t(4, 54, "eau (lente)"))),

C("Optique", "Diffraction",
  "Une onde qui passe par une ouverture comparable à sa longueur d'onde *s'étale.* "
  "Aucun instrument ne peut donc voir des détails plus petits qu'environ λ/2.",
  lambda s: ([s.l(4 + 6 * k, 10, 4 + 6 * k, 80) for k in range(5)], s.l(40, 4, 40, 38, "k", 2), s.l(40, 52, 40, 90, "k", 2),
             [s.arc(40, 45, r, 300, 420, "r") for r in (10, 20, 30, 40, 50)], s.t(46, 86, "fente ≈ λ"))),

C("Optique", "Fentes d'Young",
  "La lumière passant par deux fentes produit des *franges* alternées : preuve de sa nature ondulatoire. "
  "Envoyée photon par photon, la figure se construit quand même.",
  lambda s: (s.l(30, 4, 30, 30), s.l(30, 36, 30, 52), s.l(30, 58, 30, 86), s.l(96, 4, 96, 86),
             [s.l(96, 45 + 8 * k, 104, 45 + 8 * k, "r" if k % 2 == 0 else "k", 2) for k in range(-4, 5)],
             s.l(6, 45, 28, 45), s.tc(90, "franges", cx=90))),

C("Optique", "Loi de Malus",
  "Une lumière polarisée traversant un polariseur tourné d'un angle θ voit son intensité multipliée par *cos² θ.* "
  "À 90°, extinction totale : lunettes polarisantes, écrans LCD.",
  lambda s: (s.l(20, 10, 20, 50), s.l(60, 14, 76, 46, "r"), s.a(4, 30, 100, 30), s.tc(56, "I = I₀ cos²θ", "r", "b"),
             s.g([("cos(x)**2", "k")], 0, 3.14, 0, 1.1, "", "", bx=10, by=68, bw=90, bh=24))),

C("Optique", "Diffusion Rayleigh",
  "Les molécules de l'air diffusent la lumière en *1/λ⁴* : le bleu l'est 5 fois plus que le rouge. "
  "D'où le ciel bleu le jour et rouge au couchant.",
  lambda s: (s.c(14, 20, 9, "r", "r"), s.a(24, 22, 50, 32), [s.a(54, 34, 54 + dx, 34 + dy) for dx, dy in ((14, -12), (16, 6), (-4, 16), (4, -16))],
             s.pt(54, 34), s.t(4, 60, "bleu très diffusé"), s.fo(78, "I ~ 1/λ⁴"))),

C("Optique", "Arc-en-ciel",
  "Dans chaque goutte, la lumière se réfracte, se réfléchit une fois et ressort ; l'indice dépendant de la couleur, "
  "chaque teinte sort à un angle propre, autour de *42°* du point antisolaire.",
  lambda s: (s.c(54, 44, 24), s.l(4, 30, 40, 30), s.l(40, 30, 74, 58, "r"), s.l(74, 58, 46, 66, "r"), s.l(46, 66, 10, 90, "r"),
             s.t(66, 74, "≈ 42°"))),

C("Optique", "Critère de Rayleigh",
  "Deux points sont *séparables* si le maximum de l'un tombe sur le premier minimum de l'autre : "
  "θ ≈ 1,22 λ/D. Plus le miroir d'un télescope est grand, plus il voit fin.",
  lambda s: (s.f("(sin(3*(x-4))/(3*(x-4)+1e-9))**2", 0, 10, 0, 1.1, 4, 4, 100, 56), s.f("(sin(3*(x-5.05))/(3*(x-5.05)+1e-9))**2", 0, 10, 0, 1.1, 4, 4, 100, 56, "r"),
             s.l(4, 60, 104, 60), s.fo(76, "θ ≈ 1,22 λ/D"))),

C("Optique", "Laser",
  "Un photon peut forcer un atome excité à émettre un *photon jumeau* (même direction, phase, couleur). "
  "Avec une inversion de population et deux miroirs, la lumière s'amplifie.",
  lambda s: (s.l(14, 20, 40, 20), s.l(14, 64, 40, 64), s.pt(27, 20, "r", 3), s.a(27, 24, 27, 60), s.onde(44, 104, 34, 3, 10),
             s.onde(44, 104, 50, 3, 10, "r"), s.t(4, 74, "émission stimulée"), s.t(4, 86, "LASER", "r", "b"))),

C("Optique", "Relation de conjugaison",
  "Une lentille mince fait l'image d'un objet selon *1/OA' − 1/OA = 1/f'.* "
  "Objet au foyer : image à l'infini ; c'est le principe de la loupe et de l'œil.",
  lambda s: (s.l(4, 46, 104, 46), s.aa(54, 10, 54, 82), s.a(20, 46, 20, 26), s.a(84, 46, 84, 70, "r"),
             s.l(20, 26, 54, 26), s.l(54, 26, 84, 70), s.l(20, 26, 84, 70), s.pt(74, 46), s.t(72, 48, "F'"),
             s.t(4, 86, "1/OA' − 1/OA = 1/f'", "r"))),

C("Optique", "Effet Tcherenkov",
  "Une particule chargée plus rapide que la lumière *dans un milieu* (pas dans le vide) émet un cône de lumière "
  "bleue : la lueur des piscines de réacteurs nucléaires.",
  lambda s: ([s.c(90 - 18 * k, 40, 4 + 7 * k) for k in range(5)], s.pt(98, 40, "r", 3), s.l(98, 40, 18, 8, "r"), s.l(98, 40, 18, 72, "r"),
             s.t(4, 84, "v > c/n"))),

C("Optique", "Biréfringence",
  "Certains cristaux (calcite) ont un indice qui dépend de la polarisation : un rayon s'y *dédouble* en deux. "
  "Écrire sur une calcite fait voir le texte en double.",
  lambda s: (s.p([(20, 20), (70, 20), (90, 70), (40, 70)], "k", ferme=True), s.a(4, 44, 34, 44), s.l(34, 44, 62, 44), s.l(34, 44, 66, 56, "r"),
             s.a(62, 44, 104, 44), s.a(66, 56, 104, 56, "r"), s.t(4, 80, "rayons o et e"))),

C("Optique", "Mirage",
  "Au-dessus d'une route chaude, l'air plus léger a un indice plus faible : la lumière se *courbe vers le haut* "
  "et le ciel semble se refléter au sol comme une flaque.",
  lambda s: (s.r(4, 70, 104, 76, "k", "k"), s.f("0.012*(x-50)**2", 0, 100, 0, 40, 4, 10, 100, 56, "r", 2), s.c(4, 10, 3),
             s.t(4, 80, "air chaud : n plus faible"))),

C("Optique", "Holographie",
  "Un hologramme enregistre la lumière d'un objet *en amplitude et en phase*, par interférence avec un faisceau de "
  "référence : il restitue une image en relief.",
  lambda s: (s.l(80, 4, 80, 90, "k", 2), s.onde(4, 80, 24, 3, 9), s.onde(30, 80, 60, 3, 9, "r"), s.r(10, 50, 26, 70),
             s.t(4, 74, "objet"), s.t(4, 10, "référence"), s.t(84, 92, "film"))),

# ------------------------------------------------------------------ ÉLECTRICITÉ
C("Électricité", "Loi d'Ohm",
  "Dans un conducteur ohmique, le courant est *proportionnel à la tension* : U = R·I. "
  "La résistance vient des collisions des électrons avec le réseau d'atomes.",
  lambda s: (s.g([("x", "r")], 0, 1, 0, 1.1, "I", "U"), s.fo(80, "U = R·I"))),

C("Électricité", "Lois de Kirchhoff",
  "La somme des courants entrant dans un nœud est nulle (*la charge se conserve*), et la somme des tensions "
  "autour d'une maille aussi (*l'énergie se conserve*).",
  lambda s: (s.pt(54, 40, "k", 3), s.a(10, 40, 50, 40), s.a(58, 40, 96, 20, "r"), s.a(58, 40, 96, 60, "r"),
             s.t(10, 30, "I₁"), s.t(84, 10, "I₂", "r"), s.t(84, 64, "I₃", "r"), s.fo(82, "I₁ = I₂ + I₃"))),

C("Électricité", "Induction de Faraday",
  "Un flux magnétique *variable* à travers un circuit y crée une tension : e = −dΦ/dt. "
  "Principe des alternateurs, transformateurs et plaques à induction.",
  lambda s: (s.el(54, 40, 30, 10), s.el(54, 52, 30, 10), s.r(46, 4, 62, 30, "r", "r"), s.a(54, 34, 54, 60, "r"),
             s.t(66, 10, "N", "r"), s.fo(82, "e = −dΦ/dt"))),

C("Électricité", "Loi de Lenz",
  "Le courant induit *s'oppose à la cause* qui lui donne naissance. Un aimant tombant dans un tube de cuivre "
  "est freiné : ralentisseurs des camions.",
  lambda s: (s.r(36, 4, 72, 90), s.r(46, 36, 62, 52, "r", "r"), s.a(54, 56, 54, 70), s.a(54, 30, 54, 18, "r"),
             s.t(76, 60, "chute"), s.t(76, 20, "freinage", "r"))),

C("Électricité", "Force de Laplace",
  "Un conducteur parcouru par un courant dans un champ magnétique subit une force *F = I·L × B.* "
  "C'est elle qui fait tourner tous les moteurs électriques.",
  lambda s: ([s.c(14 + 20 * i, 14 + 20 * j, 3) for i in range(5) for j in range(3)], s.l(4, 56, 104, 56, "k", 2),
             s.a(20, 62, 44, 62), s.t(48, 60, "I"), s.a(70, 56, 70, 30, "r"), s.t(74, 32, "F", "r"), s.t(4, 80, "B sortant"))),

C("Électricité", "Équations de Maxwell",
  "Quatre équations relient champs électrique et magnétique. Elles prédisent des *ondes* se propageant à "
  "c = 1/√(ε₀μ₀) : la lumière est une onde électromagnétique.",
  lambda s: (s.onde(4, 104, 30, 14, 40, "r"), s.l(4, 30, 104, 30), [s.l(4 + 5 * k, 30 + 6 * __import__('math').sin(6.283 * 5 * k / 40), 9 + 5 * k, 30 + 6 * __import__('math').sin(6.283 * 5 * k / 40) - 4) for k in range(20)],
             s.t(4, 50, "E (rouge), B (noir)"), s.fo(70, "c = 1/√(ε₀μ₀)"))),

C("Électricité", "Effet Joule",
  "Un courant dans une résistance dissipe une puissance *P = R·I².* Doubler le courant quadruple la chaleur : "
  "on transporte l'électricité en haute tension pour limiter les pertes.",
  lambda s: (s.l(4, 40, 30, 40), s.ressort(30, 40, 78, 6, 7, "r"), s.l(78, 40, 104, 40),
             [s.f("2*sin(x*1.2)", 0, 10, -5, 5, 34 + 14 * i, 6, 6, 22, "r") for i in range(3)], s.fo(70, "P = R·I²"))),

C("Électricité", "Charge d'un condensateur",
  "Un condensateur se charge à travers une résistance selon une exponentielle de constante *τ = RC* : "
  "63 % en τ, 99 % en 5τ. Base des minuteries et des filtres.",
  lambda s: (s.g([("1-exp(-x)", "r")], 0, 5, 0, 1.1, "t", "u"), s.tt(25, 6, 25, 64), s.t(22, 66, "τ"), s.fo(80, "τ = RC"))),

C("Électricité", "Circuit RLC",
  "Bobine et condensateur échangent l'énergie comme un ressort et une masse : le circuit *résonne* à "
  "f₀ = 1/(2π√LC). C'est ainsi qu'une radio choisit sa station.",
  lambda s: (s.r(10, 10, 98, 60), s.ressort(30, 10, 60, 4, 4), s.l(76, 26, 76, 44, "w"), s.l(70, 31, 82, 31, "k", 2), s.l(70, 39, 82, 39, "k", 2),
             s.f("sin(x)*exp(-0.1*x)", 0, 30, -1.1, 1.1, 10, 66, 90, 22, "r"), s.t(32, 0, "L"), s.t(86, 30, "C"))),

C("Électricité", "Effet Hall",
  "Dans un conducteur traversé par un courant et plongé dans un champ magnétique, les charges dévient sur un côté : "
  "une *tension transverse* apparaît. Capteurs de position et de courant.",
  lambda s: (s.r(10, 24, 98, 56), s.a(4, 40, 30, 40), s.t(4, 30, "I"), [s.t(20 + 14 * i, 22, "−", "r", "b") for i in range(5)],
             [s.t(20 + 14 * i, 48, "+", "k", "b") for i in range(5)], s.t(10, 66, "B entrant"), s.t(10, 78, "tension de Hall ↕", "r"))),

C("Électricité", "Cage de Faraday",
  "Les charges d'un conducteur se répartissent en surface et *annulent le champ à l'intérieur.* "
  "Une voiture protège de la foudre, un ascenseur coupe le téléphone.",
  lambda s: (s.grille(20, 14, 6, 5, 12), s.t(52, 40, "E = 0", "r", "b"), [s.a(4, 10 + 14 * k, 18, 10 + 14 * k) for k in range(6)])),

C("Électricité", "Pouvoir des pointes",
  "Sur un conducteur chargé, le champ électrique est *plus intense là où la courbure est forte.* "
  "D'où le paratonnerre et les aigrettes lumineuses des feux de Saint-Elme.",
  lambda s: (s.p([(20, 80), (54, 14), (88, 80)], "k", 2), [s.a(54, 14, 54 + dx, 14 + dy, "r") for dx, dy in ((0, -12), (-10, -8), (10, -8))],
             s.a(30, 60, 20, 56), s.a(78, 60, 88, 56), s.t(60, 4, "E fort", "r"))),

C("Électricité", "Transformateur",
  "Deux bobines sur un même noyau de fer : la tension est multipliée par le *rapport des nombres de spires.* "
  "Il ne marche qu'en courant alternatif, ce qui a fait gagner Tesla contre Edison.",
  lambda s: (s.r(30, 10, 78, 70), s.r(40, 20, 68, 60), [s.l(22, 16 + 8 * k, 38, 20 + 8 * k) for k in range(6)],
             [s.l(70, 14 + 5 * k, 86, 18 + 5 * k, "r") for k in range(10)], s.fo(80, "U₂/U₁ = N₂/N₁"))),

C("Électricité", "Jonction PN",
  "En accolant un semi-conducteur dopé N (excès d'électrons) et un dopé P (trous), on obtient une diode : "
  "le courant ne passe *que dans un sens.* Base de toute l'électronique.",
  lambda s: (s.r(10, 14, 54, 44), s.r(54, 14, 98, 44, "r"), s.t(26, 22, "P"), s.t(72, 22, "N", "r"),
             s.p([(30, 70), (30, 90), (50, 80)], "k", f="k"), s.l(50, 70, 50, 90, "k", 2), s.l(10, 80, 30, 80), s.l(50, 80, 98, 80))),

C("Électricité", "Transistor",
  "Un petit courant ou une petite tension sur la commande *pilote un grand courant* : le transistor amplifie "
  "ou commute. Un processeur en contient des dizaines de milliards.",
  lambda s: (s.c(54, 44, 22), s.l(20, 44, 46, 44), s.l(46, 30, 46, 58, "k", 2), s.l(46, 36, 66, 20), s.l(46, 52, 66, 68, "r"),
             s.a(56, 60, 64, 66, "r"), s.t(4, 34, "base"), s.t(68, 10, "collecteur"), s.t(68, 74, "émetteur", "r"))),
]
