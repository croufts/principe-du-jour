"""Cartes : informatique et information (30)."""
import math

from schemas import C

CARTES = [
C("Info", "Machine de Turing",
  "Un ruban, une tête de lecture et une table de règles suffisent pour *calculer tout ce qui est calculable.* "
  "Votre ordinateur n'est qu'une machine de Turing très rapide.",
  lambda s: ([s.box(4 + 14 * i, 30, 14, 16, "01101001"[i]) for i in range(7)], s.a(46, 10, 46, 28, "r"), s.box(30, 0, 32, 10, "état", "r"))),

C("Info", "Problème de l'arrêt",
  "Aucun programme ne peut décider, pour tout programme, s'il *finira par s'arrêter.* Turing (1936) l'a prouvé par "
  "l'absurde : certaines questions n'ont pas d'algorithme.",
  lambda s: (s.box(20, 10, 68, 18, "s'arrête ?"), s.a(54, 30, 30, 50), s.a(54, 30, 78, 50), s.t(20, 52, "oui"), s.t(70, 52, "non"),
             s.t(14, 70, "indécidable", "r", "b"))),

C("Info", "Entropie de Shannon",
  "L'information d'un message se mesure à son imprévisibilité : *H = −Σ p·log₂ p* bits. "
  "C'est la limite absolue de la compression sans perte.",
  lambda s: (s.g([("-x*log2(x)-(1-x)*log2(1-x)", "r")], 0.01, 0.99, 0, 1.1, "p", "H"), s.t(44, 0, "1 bit"))),

C("Info", "Codes correcteurs",
  "Ajouter de la redondance bien choisie permet de *détecter et corriger des erreurs* sans retransmettre. "
  "QR codes, CD et sondes spatiales y survivent aux rayures et au bruit.",
  lambda s: (s.t(4, 6, "1011 → 1011010", "k", "n"), s.t(4, 30, "reçu :"), s.t(38, 30, "10"), s.t(50, 30, "0", "r", "b"), s.t(57, 30, "1010"), s.t(4, 54, "→ erreur corrigée", "r"))),

C("Info", "Théorème de Nyquist-Shannon",
  "Pour numériser un signal sans perte, il faut l'échantillonner à *plus de deux fois sa fréquence maximale.* "
  "D'où les 44,1 kHz des CD pour une oreille plafonnant à 20 kHz.",
  lambda s: (s.f("sin(x)", 0, 12.6, -1.2, 1.2, 4, 4, 100, 50), [s.pt(4 + 100 * k / 16, 29 - 21 * math.sin(12.6 * k / 16), "r", 2) for k in range(17)],
             s.fo(70, "fₑ > 2·f_max"))),

C("Info", "Complexité algorithmique",
  "Ce qui compte n'est pas la vitesse d'une machine mais la *croissance du temps* avec la taille du problème : "
  "n log n se calcule, 2ⁿ devient vite impossible.",
  lambda s: (s.g(["x", "x*log2(x)/3", ("2**x/40", "r")], 1, 9, 0, 12, "n", "temps"), s.t(66, 4, "2ⁿ", "r"), s.t(84, 46, "n"))),

C("Info", "P = NP ?",
  "Si une solution se *vérifie* vite, peut-on aussi la *trouver* vite ? Personne ne le sait. "
  "Si P = NP, la plupart de la cryptographie s'effondrerait.",
  lambda s: (s.c(54, 40, 32), s.c(44, 46, 16, "r"), s.t(36, 42, "P", "r", "b"), s.t(66, 20, "NP", "k", "b"), s.tc(80, "1 M$ à qui tranche"))),

C("Info", "NP-complétude",
  "Des milliers de problèmes (voyageur de commerce, sudoku généralisé) sont équivalents : *en résoudre un vite les résoudrait tous.* "
  "On les attaque par approximations.",
  lambda s: ([s.pt(x, y, "r", 3) for x, y in ((14, 14), (90, 10), (70, 60), (24, 66), (52, 34))], s.p([(14, 14), (52, 34), (90, 10), (70, 60), (24, 66), (14, 14)]),
             s.t(4, 76, "plus court circuit ?"))),

C("Info", "Diviser pour régner",
  "Découper un problème en moitiés, les résoudre puis combiner : le tri fusion range n éléments en *n log n* étapes, "
  "un million d'éléments en 20 millions au lieu de 10¹².",
  lambda s: (s.box(24, 2, 60, 14, "8 4 2 6"), s.box(8, 26, 40, 14, "8 4"), s.box(60, 26, 40, 14, "2 6"), s.l(40, 16, 28, 26), s.l(68, 16, 80, 26),
             s.box(24, 56, 60, 14, "2 4 6 8", "r", "r"), s.a(28, 42, 40, 54), s.a(80, 42, 68, 54))),

C("Info", "Recherche dichotomique",
  "Dans une liste triée, on regarde le milieu et on élimine la moitié à chaque coup : *20 questions suffisent* "
  "pour trouver un élément parmi un million.",
  lambda s: (s.r(4, 10, 104, 22), s.l(54, 6, 54, 26, "r", 2), s.r(54, 30, 104, 42), s.l(79, 26, 79, 46, "r", 2), s.r(54, 50, 79, 62), s.fo(78, "log₂(10⁶) ≈ 20"))),

C("Info", "Cryptographie à clé publique",
  "On chiffre avec une clé publique, on déchiffre avec une clé privée : *multiplier deux grands premiers est facile*, "
  "retrouver les facteurs est quasi impossible (RSA).",
  lambda s: (s.box(4, 10, 40, 16, "public"), s.a(46, 18, 62, 18), s.box(64, 10, 40, 16, "privé", "r", "r"), s.t(4, 40, "p × q = N : facile"),
             s.t(4, 54, "N → p, q : très dur", "r"))),

C("Info", "Échange de Diffie-Hellman",
  "Deux personnes peuvent convenir d'un *secret commun en ne s'échangeant que des valeurs publiques* : comme mélanger des couleurs "
  "qu'on ne sait pas démélanger.",
  lambda s: (s.c(20, 20, 10), s.c(88, 20, 10), s.a(32, 20, 76, 20), s.a(76, 26, 32, 26), s.c(20, 60, 10, "r", "r"), s.c(88, 60, 10, "r", "r"),
             s.t(36, 68, "même secret", "r"))),

C("Info", "Fonction de hachage",
  "Elle transforme n'importe quelle donnée en une empreinte de taille fixe ; *changer un bit change tout*, "
  "et on ne peut pas remonter à l'original. Mots de passe et blockchains en dépendent.",
  lambda s: (s.box(4, 10, 44, 14, "bonjour"), s.a(50, 17, 60, 17), s.t(62, 12, "2cf24…"), s.box(4, 40, 44, 14, "Bonjour"), s.a(50, 47, 60, 47), s.t(62, 42, "9172e…", "r"))),

C("Info", "Compression de Huffman",
  "Donner les *codes les plus courts aux symboles les plus fréquents* : le « e » prend 3 bits, le « z » 10. "
  "On s'approche ainsi de la limite de Shannon.",
  lambda s: (s.pt(54, 6), s.l(54, 6, 30, 26), s.l(54, 6, 78, 26), s.t(24, 28, "e", "r", "b"), s.l(78, 26, 66, 46), s.l(78, 26, 90, 46), s.l(90, 46, 98, 64),
             s.t(4, 66, "e = 0  z = 1111…"))),

C("Info", "Complexité de Kolmogorov",
  "La complexité d'une donnée est la longueur du *plus court programme* qui la produit. « 01 » répété un million de fois est simple ; "
  "une suite vraiment aléatoire est incompressible.",
  lambda s: (s.t(4, 10, "0101010101…", "k", "n"), s.t(4, 26, "→ « 01 × 10⁶ »"), s.t(4, 48, "1101000110…", "r", "n"), s.t(4, 64, "→ aucun raccourci", "r"))),

C("Info", "Neurone artificiel",
  "Il fait une *somme pondérée* de ses entrées et la passe dans une fonction non linéaire. Empilés par milliards et réglés "
  "sur des données, ces neurones forment l'IA moderne.",
  lambda s: ([s.pt(10, 14 + 22 * i) for i in range(3)], [s.l(12, 14 + 22 * i, 50, 36) for i in range(3)], s.c(56, 36, 8, "r"), s.t(52, 30, "Σ", "r"),
             s.a(64, 36, 96, 36), s.t(26, 70, "y = f(Σ wᵢxᵢ)"))),

C("Info", "Descente de gradient",
  "Pour minimiser une erreur, on fait de petits pas *dans la direction de la plus forte pente descendante.* "
  "C'est ainsi qu'on entraîne les réseaux de neurones.",
  lambda s: (s.g(["(x-3)**2/4"], 0, 7, 0, 3, "", ""), [s.pt(6 + 96 * x / 7, 64 - 58 * ((x - 3) ** 2 / 4) / 3, "r", 2) for x in (0.3, 1.1, 1.8, 2.3, 2.7, 2.9)])),

C("Info", "Rétropropagation",
  "L'erreur de sortie d'un réseau de neurones est renvoyée couche par couche grâce à la *règle de dérivation en chaîne* : "
  "chaque poids sait comment varier pour réduire l'erreur.",
  lambda s: ([s.pt(14 + 40 * j, 14 + 20 * i, "k", 3) for j in range(3) for i in range(3)], [s.l(14 + 40 * j, 14 + 20 * i, 54 + 40 * j, 14 + 20 * k) for j in range(2) for i in range(3) for k in range(3)],
             s.a(100, 74, 10, 74, "r"), s.t(30, 78, "erreur", "r"))),

C("Info", "Surapprentissage",
  "Un modèle trop souple *apprend le bruit* de ses données d'entraînement par cœur et prédit mal les nouvelles. "
  "Il faut le juger sur des données qu'il n'a jamais vues.",
  lambda s: ([s.pt(6 + 12 * i, 40 - 14 * math.sin(i / 2.5) + (5 if i % 2 else -5), "k", 2) for i in range(9)], s.f("14*sin(x/30)", 0, 96, -30, 30, 6, 10, 96, 60),
             s.p([(6 + 12 * i, 40 - 14 * math.sin(i / 2.5) + (5 if i % 2 else -5)) for i in range(9)], "r"))),

C("Info", "Test de Turing",
  "Si un interlocuteur ne peut pas distinguer une machine d'un humain par écrit, faut-il dire que la machine pense ? "
  "Turing (1950) proposait de *remplacer la question par un test.*",
  lambda s: (s.box(0, 10, 40, 18, "humain"), s.box(62, 4, 46, 16, "machine", "r", "r"), s.box(62, 30, 46, 16, "humain"), s.a(42, 19, 60, 12), s.a(42, 19, 60, 38),
             s.t(40, 62, "?", "r", "g"))),

C("Info", "Algorithme de Dijkstra",
  "Pour trouver le plus court chemin dans un réseau, on explore les nœuds *par distance croissante* depuis le départ, "
  "en gardant la meilleure route connue. Votre GPS en dérive.",
  lambda s: ([s.pt(x, y, "k", 3) for x, y in ((10, 40), (40, 14), (40, 66), (74, 30), (98, 50))], s.l(10, 40, 40, 14, "r", 2), s.l(10, 40, 40, 66), s.l(40, 14, 74, 30, "r", 2),
             s.l(40, 66, 98, 50), s.l(74, 30, 98, 50, "r", 2), s.t(20, 18, "2"), s.t(20, 56, "5"), s.t(56, 14, "3"), s.t(84, 32, "1"))),

C("Info", "Loi de Moore",
  "Le nombre de transistors sur une puce *double environ tous les deux ans* depuis 1965 : un téléphone contient aujourd'hui "
  "des dizaines de milliards de transistors.",
  lambda s: (s.g([("x", "r")], 0, 10, 0, 10, "année", "log N"), s.t(50, 52, "1970 : 2000"), s.t(40, 4, "2024 : 10¹¹"))),

C("Info", "Logique booléenne",
  "Avec deux valeurs (vrai, faux) et trois opérations (ET, OU, NON), on construit *tout calcul.* "
  "Une seule porte, le NON-ET, suffit même à tout fabriquer.",
  lambda s: (s.p([(20, 10), (40, 10), (40, 46), (20, 46)], ferme=True), s.arc(40, 28, 18, 270, 450), s.c(62, 28, 3, "r"), s.l(4, 18, 20, 18), s.l(4, 38, 20, 38),
             s.l(65, 28, 100, 28), s.t(4, 60, "NON-ET universel", "r"))),

C("Info", "Machine de von Neumann",
  "Programme et données sont rangés *dans la même mémoire* : un ordinateur peut charger un nouveau programme comme n'importe "
  "quelle donnée. Toutes nos machines en dérivent.",
  lambda s: (s.box(30, 4, 48, 18, "CPU", "r", "r"), s.box(30, 56, 48, 18, "mémoire"), s.aa(54, 24, 54, 54), s.t(58, 30, "programme"), s.t(58, 40, "+ données"))),

C("Info", "Hiérarchie mémoire",
  "Une mémoire est soit rapide, soit grande, soit bon marché. On empile donc registres, caches, RAM et disque : "
  "*la localité des accès* fait croire à une mémoire rapide et immense.",
  lambda s: ([s.r(54 - w / 2, 4 + 18 * k, 54 + w / 2, 18 + 18 * k, "r" if k == 0 else "k") for k, w in enumerate((20, 44, 70, 100))],
             s.t(4, 4, "1 ns", "r"), s.t(4, 76, "10 ms"))),

C("Info", "Consensus distribué",
  "Des ordinateurs qui se parlent par un réseau peu fiable doivent *s'accorder sur une valeur* malgré des pannes. "
  "Impossible si un tiers trahit (généraux byzantins).",
  lambda s: ([s.c(54 + 28 * math.cos(a), 40 + 28 * math.sin(a), 7, "r" if k == 2 else "k") for k, a in enumerate([j * 1.257 for j in range(5)])],
             s.t(4, 76, "n > 3f traîtres"))),

C("Info", "Théorème CAP",
  "Un système réparti ne peut garantir à la fois *cohérence, disponibilité et tolérance aux coupures* : en cas de coupure réseau, "
  "il faut sacrifier l'une des deux premières.",
  lambda s: (s.p([(54, 6), (94, 66), (14, 66)], ferme=True), s.t(50, 0, "C"), s.t(4, 66, "A"), s.t(98, 66, "P", "r"), s.tc(76, "2 sur 3"))),

C("Info", "Bit quantique et Shor",
  "L'algorithme de Shor factorise les grands nombres *exponentiellement plus vite* qu'un ordinateur classique. "
  "Un ordinateur quantique assez grand casserait RSA.",
  lambda s: (s.g(["2**(x/1.5)/20", ("x**2/50", "r")], 1, 10, 0, 5, "taille", "temps"), s.t(60, 4, "classique"), s.t(70, 48, "Shor", "r"))),

C("Info", "Automates cellulaires",
  "Des cellules sur une grille suivent des règles locales simples ; dans le Jeu de la vie de Conway, apparaissent des structures "
  "qui *se déplacent, se reproduisent et calculent.*",
  lambda s: (s.grille(24, 10, 6, 6, 10), [s.r(25 + 10 * i, 11 + 10 * j, 33 + 10 * i, 19 + 10 * j, "r", "r") for i, j in ((2, 1), (3, 2), (1, 3), (2, 3), (3, 3))],
             s.t(4, 76, "planeur", "r"))),

C("Info", "Tolérance aux pannes",
  "Trois copies qui votent à la majorité tolèrent une panne : si chaque copie échoue avec 1 %, le système échoue *0,03 %* "
  "du temps. Avions et sondes doublent ou triplent tout.",
  lambda s: ([s.box(4, 6 + 22 * i, 30, 16, "A", "r" if i == 1 else "k") for i in range(3)], [s.a(36, 14 + 22 * i, 60, 36) for i in range(3)], s.box(62, 28, 40, 16, "vote"),
             s.t(4, 76, "2 sur 3 l'emportent"))),
]
