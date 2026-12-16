"""Cartes : astronomie-cosmologie (25) et sciences de la Terre (15)."""
import math
import random

from schemas import C

CARTES = [
# ------------------------------------------------------------------ ASTRO
C("Astro", "Lois de Kepler",
  "Les planètes décrivent des ellipses dont le Soleil occupe un foyer, *balaient des aires égales en des temps égaux*, "
  "et T² ~ a³. Elles vont plus vite près du Soleil.",
  lambda s: (s.el(54, 36, 44, 26), s.pt(32, 36, "r", 4), s.p([(32, 36), (98, 36), (96, 46)], "r", f="r"), s.p([(32, 36), (12, 30), (14, 44)], "k", f="k"),
             s.fo(78, "T² ~ a³"))),

C("Astro", "Gravitation universelle",
  "Deux masses s'attirent avec une force proportionnelle à leurs masses et *inversement proportionnelle au carré* de leur distance. "
  "La même loi fait tomber la pomme et tourner la Lune.",
  lambda s: (s.c(20, 34, 12, "k", "k"), s.c(88, 34, 6, "r", "r"), s.a(34, 34, 50, 34), s.a(80, 34, 64, 34, "r"), s.fo(66, "F = G·m₁m₂ / r²"))),

C("Astro", "Vitesse de libération",
  "Pour échapper définitivement à un astre, il faut une vitesse *v = √(2GM/r)* : 11,2 km/s sur Terre. "
  "Si elle dépasse celle de la lumière, l'astre est un trou noir.",
  lambda s: (s.c(30, 60, 20, "k", "k"), s.a(30, 40, 30, 4, "r"), s.arc(30, 60, 34, 200, 340), s.t(36, 10, "11,2 km/s", "r"), s.fo(84, "v = √(2GM/r)"))),

C("Astro", "Trou noir",
  "Quand une masse est comprimée sous son *rayon de Schwarzschild* (2GM/c²), même la lumière ne peut s'échapper. "
  "La Terre devrait tenir dans 9 mm.",
  lambda s: (s.c(54, 38, 14, "k", "k"), s.c(54, 38, 22, "r"), s.el(54, 38, 46, 8), s.t(64, 60, "horizon", "r"), s.fo(80, "r = 2GM/c²"))),

C("Astro", "Rayonnement de Hawking",
  "Par effets quantiques près de l'horizon, un trou noir *émet un faible rayonnement* et s'évapore lentement. "
  "Sa température est inversement proportionnelle à sa masse.",
  lambda s: (s.c(54, 38, 14, "k", "k"), [s.a(54 + 18 * math.cos(a), 38 + 18 * math.sin(a), 54 + 30 * math.cos(a), 38 + 30 * math.sin(a), "r") for a in [k * 1.05 for k in range(6)]],
             s.fo(80, "T ~ 1/M"))),

C("Astro", "Loi de Hubble-Lemaître",
  "Les galaxies s'éloignent avec une vitesse *proportionnelle à leur distance* : v = H₀·d. "
  "L'espace lui-même s'étend, comme un pain aux raisins qui gonfle.",
  lambda s: (s.g([("x", "r")], 0, 10, 0, 10, "distance", "vitesse"), [s.pt(6 + 9.6 * x, 64 - 5.8 * (x + dy), "k", 2) for x, dy in ((1, .5), (2, -.4), (3.5, .8), (5, -.6), (6.5, .3), (8, -.5), (9, .6))],
             s.fo(78, "v = H₀·d"))),

C("Astro", "Fond diffus cosmologique",
  "380 000 ans après le Big Bang, l'Univers devient transparent ; cette lumière, refroidie par l'expansion, "
  "nous parvient de partout à *2,7 K*, avec des fluctuations d'un cent-millième.",
  lambda s: (s.el(54, 38, 48, 26), [s.pt(54 + 42 * r * math.cos(a), 38 + 22 * r * math.sin(a), "r" if i % 2 else "k", 1) for i, (r, a) in enumerate([(lambda g: [(math.sqrt(g.random()), g.random() * 6.283) for _ in range(70)])(random.Random(3))][0])],
             s.fo(80, "T = 2,725 K"))),

C("Astro", "Inflation cosmique",
  "Dans la première fraction de seconde, l'Univers aurait grandi d'un facteur *10²⁶ au moins.* "
  "Cela expliquerait pourquoi il est si homogène et si plat.",
  lambda s: (s.g([("0.05*x if x<3 else (0.15+0.9*(x-3) if x<3.8 else 0.87+0.03*(x-3.8))", "r")], 0, 10, 0, 1.1, "temps", "taille"), s.t(50, 40, "inflation", "r"))),

C("Astro", "Matière noire",
  "Les étoiles en périphérie des galaxies tournent *trop vite* pour la seule matière visible : une masse invisible, "
  "cinq fois plus abondante, doit les retenir.",
  lambda s: (s.g(["1/sqrt(x)", ("1-exp(-2*x)", "r")], 0.2, 10, 0, 1.4, "rayon", "vitesse"), s.t(64, 10, "observé", "r"), s.t(70, 36, "prévu"))),

C("Astro", "Énergie noire",
  "Depuis 5 milliards d'années, l'expansion de l'Univers *accélère* (Nobel 2011). Une énergie du vide, de nature inconnue, "
  "représenterait 68 % du contenu de l'Univers.",
  lambda s: (s.barres([68, 27, 5], 10, 6, 90, 54, ["r", "k", "k"]), s.t(4, 64, "énergie noire", "r"), s.t(30, 76, "matière noire"), s.t(76, 64, "atomes"))),

C("Astro", "Nucléosynthèse stellaire",
  "Les étoiles fusionnent l'hydrogène en hélium, puis en carbone, oxygène… jusqu'au fer. Les éléments plus lourds naissent "
  "dans les supernovas et les collisions d'étoiles. *Nous sommes poussières d'étoiles.*",
  lambda s: ([s.c(54, 40, r, "r" if r == 36 else "k") for r in (8, 16, 24, 30, 36)], s.t(50, 34, "Fe"), s.t(64, 22, "Si"), s.t(74, 12, "O"), s.t(92, 2, "H", "r"))),

C("Astro", "Diagramme HR",
  "En plaçant les étoiles selon leur température et leur luminosité, la plupart s'alignent sur la *séquence principale* ; "
  "géantes rouges et naines blanches occupent d'autres régions.",
  lambda s: (s.axes(6, 4, 96, 64, "T ←", "L"), s.p([(14, 10), (40, 30), (70, 50), (98, 62)], "k", 3), s.el(84, 22, 12, 6, "r", "r"), s.el(24, 58, 10, 4),
             s.t(66, 4, "géantes", "r"), s.t(36, 52, "naines"))),

C("Astro", "Limite de Chandrasekhar",
  "Une naine blanche tient grâce à la pression des électrons dégénérés, mais seulement jusqu'à *1,4 masse solaire.* "
  "Au-delà, elle s'effondre en étoile à neutrons ou explose.",
  lambda s: (s.g([("sqrt(max(0,1-(x/1.44)**(4/3)))", "r")], 0, 1.6, 0, 1.1, "M/M☉".replace("☉", "s"), "R"), s.tt(87, 4, 87, 64), s.t(74, 6, "1,4"))),

C("Astro", "Lentille gravitationnelle",
  "Une masse courbe l'espace-temps et *dévie la lumière* qui passe près d'elle : une galaxie lointaine apparaît en arcs "
  "ou en anneau autour d'un amas.",
  lambda s: (s.pt(6, 40, "r", 3), s.c(54, 40, 8, "k", "k"), s.p([(6, 40), (54, 14), (100, 40)], "r"), s.p([(6, 40), (54, 66), (100, 40)], "r"), s.t(84, 50, "nous"))),

C("Astro", "Paradoxe d'Olbers",
  "Si l'Univers était infini, éternel et rempli d'étoiles, *la nuit serait aussi lumineuse que le Soleil.* "
  "Elle est noire parce que l'Univers a un âge fini et s'étend.",
  lambda s: (s.r(4, 4, 104, 70, "k", "k"), [s.pt(x, y, "w", 1) for x, y in [(lambda r: [(r.randint(8, 100), r.randint(8, 66)) for _ in range(40)])(random.Random(7))][0]], s.t(4, 76, "âge fini = nuit noire", "r"))),

C("Astro", "Points de Lagrange",
  "Dans le système Terre-Soleil, cinq points permettent à un petit objet de *rester immobile* par rapport aux deux. "
  "Le télescope James-Webb est placé en L2, à 1,5 million de km.",
  lambda s: (s.c(20, 40, 10, "k", "k"), s.c(80, 40, 4), [s.pt(x, y, "r", 2) for x, y in ((66, 40), (94, 40), (8, 40), (50, 12), (50, 68))],
             s.t(96, 30, "L2", "r"), s.arc(20, 40, 60, 330, 30))),

C("Astro", "Limite de Roche",
  "Trop près d'une planète, un satellite est *déchiré par les marées* : la gravité tire plus fort sur sa face proche. "
  "Les anneaux de Saturne sont à l'intérieur de cette limite.",
  lambda s: (s.c(36, 36, 12, "k", "k"), s.c(36, 36, 30, "r"), [s.pt(72 + 5 * i, 36 + (i % 2) * 4, "k", 2) for i in range(5)],
             s.t(4, 76, "limite de Roche", "r"))),

C("Astro", "Marées",
  "La Lune attire davantage le côté de la Terre qui lui fait face que le côté opposé : l'océan forme *deux bourrelets*, "
  "d'où deux marées par jour.",
  lambda s: (s.c(30, 40, 16, "k", "k"), s.el(30, 40, 30, 20, "r"), s.c(94, 40, 6), s.a(64, 40, 84, 40))),

C("Astro", "Rotation synchrone",
  "Les marées ont freiné la rotation de la Lune jusqu'à ce qu'elle tourne en *autant de temps qu'elle orbite* : "
  "elle nous montre toujours la même face.",
  lambda s: (s.c(54, 40, 10, "k", "k"), s.c(54, 40, 32), [s.c(54 + 32 * math.cos(a), 40 + 32 * math.sin(a), 6) for a in (0, 1.57, 3.14, 4.71)],
             [s.pt(54 + 27 * math.cos(a), 40 + 27 * math.sin(a), "r", 2) for a in (0, 1.57, 3.14, 4.71)])),

C("Astro", "Saisons",
  "Les saisons ne viennent pas de la distance au Soleil mais de l'*inclinaison de l'axe terrestre* (23,4°) : "
  "les rayons arrivent plus droits et plus longtemps en été.",
  lambda s: (s.c(54, 40, 18), s.l(46, 18, 62, 62, "r", 2), s.l(36, 40, 72, 40), [s.a(4, 26 + 10 * k, 32, 26 + 10 * k) for k in range(4)], s.t(70, 64, "23,4°", "r"))),

C("Astro", "Parallaxe",
  "Vue à six mois d'intervalle, une étoile proche *se déplace* sur le fond du ciel. Cet angle minuscule donne sa distance : "
  "le parsec correspond à une seconde d'arc.",
  lambda s: (s.c(54, 66, 4, "k", "k"), s.c(16, 66, 3), s.c(92, 66, 3), s.pt(54, 10, "r", 3), s.l(16, 66, 54, 10), s.l(92, 66, 54, 10), s.arc(54, 10, 12, 56, 124, "r"),
             s.t(60, 4, "p", "r"))),

C("Astro", "Céphéides",
  "Ces étoiles pulsent avec une période liée à leur *luminosité réelle* (Henrietta Leavitt). Leur éclat apparent donne alors "
  "leur distance : les premières règles de l'Univers.",
  lambda s: (s.f("0.5+0.4*((x%1)<0.2 and (x%1)*5 or 1-((x%1)-0.2)/0.8)", 0, 3, 0, 1, 4, 4, 100, 36, "r"), s.g([("x", "k")], 0, 1, 0, 1, "période", "L", by=44, bh=30))),

C("Astro", "Redshift",
  "La lumière d'une galaxie lointaine arrive *étirée vers le rouge* par l'expansion de l'espace : z = Δλ/λ. "
  "Les galaxies les plus lointaines ont z > 10.",
  lambda s: (s.l(4, 20, 104, 20), [s.l(x, 12, x, 28) for x in (20, 46, 70)], s.l(4, 52, 104, 52, "r"), [s.l(x, 44, x, 60, "r") for x in (32, 60, 86)],
             s.a(20, 32, 32, 40, "r"), s.t(4, 70, "z = Δλ / λ"))),

C("Astro", "Paradoxe de Fermi",
  "La Galaxie compte des centaines de milliards d'étoiles et des milliards d'années : *où sont les autres civilisations ?* "
  "L'équation de Drake tente d'en estimer le nombre.",
  lambda s: ([s.pt(x, y, "k", 1) for x, y in [(lambda r: [(r.randint(4, 104), r.randint(4, 76)) for _ in range(60)])(random.Random(11))][0]], s.t(46, 30, "?", "r", "g"))),

C("Astro", "Planètes extrasolaires",
  "Quand une planète passe devant son étoile, l'éclat baisse *d'une fraction infime* pendant quelques heures. "
  "Plus de 5000 exoplanètes ont été découvertes ainsi ou par effet Doppler.",
  lambda s: (s.c(54, 22, 16), s.c(48, 22, 3, "k", "k"), s.f("1-0.15*(abs(x)<1)", -4, 4, 0, 1.1, 4, 44, 100, 30, "r"), s.t(4, 78, "transit"))),

# ------------------------------------------------------------------ TERRE
C("Terre", "Tectonique des plaques",
  "La surface terrestre est découpée en plaques rigides qui *dérivent de quelques cm par an* sur le manteau. "
  "Leurs frontières concentrent séismes, volcans et montagnes.",
  lambda s: (s.r(4, 30, 50, 44), s.r(58, 30, 104, 44), s.a(40, 24, 20, 24, "r"), s.a(68, 24, 88, 24, "r"), s.p([(50, 44), (54, 30), (58, 44)], "r"),
             s.t(4, 54, "dorsale : écartement"), s.t(4, 66, "~ 2 à 10 cm/an"))),

C("Terre", "Subduction",
  "Une plaque océanique, plus dense, *plonge sous une autre* et fond en profondeur : le magma remonte et forme une chaîne "
  "de volcans (cordillère des Andes, Japon).",
  lambda s: (s.l(4, 26, 60, 26), s.p([(60, 26), (90, 70)], "r", 3), s.l(60, 26, 104, 26), s.p([(70, 26), (76, 12), (82, 26)]), s.a(76, 50, 76, 30, "r"),
             s.t(4, 34, "océan"), s.t(78, 2, "volcan"))),

C("Terre", "Échelle de magnitude",
  "Chaque degré de magnitude correspond à une énergie *environ 32 fois plus grande.* Un séisme de magnitude 9 libère "
  "autant qu'un million de séismes de magnitude 5.",
  lambda s: (s.barres([1, 2, 4, 8, 16, 32], 8, 6, 92, 50, ["k"] * 5 + ["r"]), s.t(8, 60, "4    5    6    7    8    9"), s.fo(78, "E × 32 par degré"))),

C("Terre", "Ondes sismiques",
  "Les ondes P (compression) traversent tout ; les ondes S (cisaillement) *ne passent pas les liquides* : "
  "leur ombre a révélé que le noyau externe de la Terre est liquide.",
  lambda s: (s.c(54, 40, 32), s.c(54, 40, 14, "r", "r"), s.pt(54, 8, "k", 3), s.l(54, 8, 26, 56), s.l(54, 8, 82, 56), s.t(40, 74, "noyau liquide", "r"))),

C("Terre", "Effet de serre",
  "Le sol réémet en infrarouge l'énergie solaire ; CO₂, vapeur d'eau et méthane *absorbent cet infrarouge* et le renvoient. "
  "Sans eux, la Terre serait à −18 °C au lieu de +15 °C.",
  lambda s: (s.l(4, 64, 104, 64, "k", 2), s.tt(4, 24, 104, 24), s.a(14, 4, 30, 62), s.a(50, 62, 56, 26, "r"), s.a(60, 26, 66, 60, "r"), s.t(70, 30, "IR", "r"),
             s.t(4, 70, "+15 °C au lieu de −18"))),

C("Terre", "Cellule de Hadley",
  "L'air chauffé à l'équateur monte, s'écoule vers les tropiques et redescend sec vers 30° : *d'où la ceinture des déserts* "
  "(Sahara) et les alizés.",
  lambda s: (s.l(4, 70, 104, 70), s.arc(54, 70, 30, 180, 360, "r"), s.a(24, 70, 28, 62, "r"), s.t(44, 72, "équateur"), s.t(4, 72, "30°"), s.t(90, 72, "30°"),
             s.t(4, 4, "désert"), s.t(80, 4, "désert"))),

C("Terre", "Force de Coriolis et cyclones",
  "La rotation de la Terre dévie les vents : vers la droite dans l'hémisphère nord. Les dépressions y tournent donc "
  "*dans le sens inverse des aiguilles d'une montre.*",
  lambda s: ([s.arc(54, 40, r, 0, 300, "r" if r == 30 else "k") for r in (10, 20, 30)], s.a(66, 18, 58, 12, "r"), s.t(4, 74, "hémisphère nord"))),

C("Terre", "Circulation thermohaline",
  "Au nord de l'Atlantique, l'eau froide et salée *plonge* et alimente un tapis roulant océanique mondial qui met "
  "un millénaire à boucler. Le Gulf Stream en fait partie.",
  lambda s: (s.p([(10, 20), (90, 20), (98, 60), (10, 60)], "r"), s.a(20, 20, 70, 20, "r"), s.a(90, 60, 30, 60), s.a(98, 26, 98, 54), s.t(4, 70, "1000 ans par tour"))),

C("Terre", "Cycle du carbone",
  "Le carbone circule entre atmosphère, océans, êtres vivants et roches. Brûler les combustibles fossiles *ressort en un siècle* "
  "un carbone stocké en millions d'années.",
  lambda s: (s.cycle(["air", "plantes", "sols", "océan"], 54, 34, 26), s.t(4, 74, "+ fossiles → air", "r"))),

C("Terre", "Paléomagnétisme",
  "Le champ magnétique terrestre *s'inverse* irrégulièrement ; les laves en gardent la trace. Les bandes symétriques de part "
  "et d'autre des dorsales ont prouvé l'expansion des océans.",
  lambda s: ([s.r(min(54 + d * (6 + 10 * k), 54 + d * (14 + 10 * k)), 10, max(54 + d * (6 + 10 * k), 54 + d * (14 + 10 * k)), 60, "r" if k % 2 else "k", "r" if k % 2 else "w") for k in range(4) for d in (1, -1)],
             s.l(54, 4, 54, 66, "k", 2), s.t(36, 70, "dorsale"))),

C("Terre", "Datation radiométrique",
  "Un isotope radioactif décroît à un rythme fixé par sa *demi-vie* : comparer parent et descendant date une roche. "
  "Le carbone 14 (5730 ans) date les restes organiques.",
  lambda s: (s.g([("exp(-0.693*x)", "r")], 0, 5, 0, 1.05, "demi-vies", "N"), s.tt(6, 35, 25, 35), s.tt(25, 35, 25, 64), s.t(28, 30, "½"))),

C("Terre", "Isostasie",
  "Les continents *flottent* sur le manteau comme des icebergs : les montagnes ont une racine profonde. "
  "La Scandinavie, libérée de ses glaces, remonte encore de 1 cm par an.",
  lambda s: (s.l(4, 30, 104, 30, "r"), s.r(20, 14, 40, 60), s.r(64, 22, 84, 42), s.t(4, 66, "racine ~ altitude"), s.t(50, 0, "manteau", "r"))),

C("Terre", "Cycle de l'eau",
  "Le Soleil évapore l'eau des océans, qui se condense en nuages puis retombe et ruisselle. Une molécule d'eau reste "
  "*9 jours* dans l'atmosphère mais 3000 ans dans l'océan.",
  lambda s: (s.cycle(["océan", "vapeur", "nuage", "pluie"], 54, 36, 26, ["k", "r", "k", "k"]))),

C("Terre", "Cycles de Milankovitch",
  "Les variations lentes de l'orbite et de l'inclinaison terrestres (23 000, 41 000 et 100 000 ans) *rythment les glaciations* "
  "du dernier million d'années.",
  lambda s: (s.f("sin(x)+0.5*sin(2.3*x)+0.3*sin(5.1*x)", 0, 20, -2, 2, 4, 6, 100, 50, "r"), s.t(4, 62, "100 000 ans"))),
C("Terre", "Albédo",
  "Part de la lumière solaire réfléchie : *90 % pour la neige fraîche*, 6 % pour l'océan. Quand la banquise fond, "
  "l'eau sombre absorbe plus et le réchauffement s'amplifie.",
  lambda s: (s.r(4, 50, 50, 66), s.r(58, 50, 104, 66, "k", "k"), s.a(14, 6, 26, 48), s.a(28, 48, 40, 10, "r"), s.a(68, 6, 80, 48), s.a(82, 48, 86, 40, "r"),
             s.t(6, 70, "neige 90 %", "r"), s.t(62, 70, "océan 6 %"))),
]
