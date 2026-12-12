from commun import Fichier

F = Fichier("SE_N1_Numerisation_CAN", "n1", "N1 — Numérisation : codage et conversion analogique-numérique", page=22)

FIG_BANDES = r"""
\begin{tikzpicture}[xscale=0.85,yscale=0.9,font=\footnotesize,>={Stealth}]
\draw[->] (0,0) -- (13.2,0) node[right]{$f$ (kHz)};
\fill[black!35] (0,0) rectangle (2,1.4); \node at (1,1.65) {utile 0 dB};
\fill[black!20] (6,0) rectangle (8,0.9); \node at (7,1.15) {P1 : $-20$ dB};
\fill[black!10] (10,0) rectangle (12,0.6); \node at (11,0.85) {P2 : $-30$ dB};
\foreach \x/\t in {0/0,2/200,4/400,6/600,8/800,10/1000,12/1200} {\draw (\x,0.08) -- (\x,-0.08) node[below]{\t};}
\end{tikzpicture}
"""
FIG_CHAINE = r"""
\begin{tikzpicture}[>={Stealth},font=\footnotesize,blk/.style={draw,minimum height=9mm,align=center,inner sep=3pt}]
\node (x) at (0,0) {$x(t)$};
\node[blk] (f) at (2.2,0) {filtre\\anti-repliement};
\node[blk] (e) at (5,0) {échantillonneur\\$f_e$};
\node[blk] (q) at (7.8,0) {quantificateur\\$N$ bits};
\node (y) at (10,0) {$x[n]$};
\draw[->] (x) -- (f); \draw[->] (f) -- (e); \draw[->] (e) -- (q); \draw[->] (q) -- (y);
\end{tikzpicture}
"""

c = F.chapitre("cours", "Questions de cours")

c.q("c1", r"""Quels sont les avantages du traitement **numérique** de l'information mis en avant dans le cours ?""",
    [r"Un bit peut être reconstitué malgré le bruit : transmission et stockage sans perte", r"Les traitements sont reproductibles et la puissance de calcul quasi illimitée",
     r"La conversion analogique-numérique n'a aucune limite de fréquence ni de précision", r"Un signal numérique n'a jamais besoin d'être filtré"],
    [0, 1], r"""Un bit est vrai ou faux : tant que le bruit ne le fait pas changer de côté du seuil, on le régénère parfaitement. Le traitement est reproductible (pas de dérive des composants) et très puissant.
Le **goulot d'étranglement** est justement la conversion : fréquence et précision limitées, et il faut un filtre analogique anti-repliement avant le CAN.""",
    ["Numérique"])

c.q("c2", r"""Comment s'écrit $-5$ en **complément à 2** sur 8 bits ?""",
    [r"$11111011$ (0xFB)", r"$10000101$ (0x85)", r"$11111010$ (0xFA)", r"$00000101$ (0x05)"],
    0, r"""$-x=\bar x+1$ : $5=00000101$, complément $11111010$, plus 1 : $11111011=\mathrm{0xFB}$.
Vérification : $\mathrm{0xFB}=251=256-5$. La réponse B est le codage « signe + valeur absolue », la C oublie le $+1$ (complément à 1).""",
    ["Complément à 2", "Codage"])

c.q("c3", r"""Quel intervalle d'entiers couvre un nombre **signé** codé en complément à 2 sur $N$ bits ?""",
    [r"$[-2^{N-1},\ 2^{N-1}-1]$", r"$[-2^{N-1}+1,\ 2^{N-1}-1]$", r"$[0,\ 2^N-1]$", r"$[-2^N,\ 2^N]$"],
    0, r"""Il y a $2^N$ codes : la moitié pour les négatifs ($-1$ à $-2^{N-1}$), l'autre pour $0$ à $2^{N-1}-1$. L'intervalle est dissymétrique (un négatif de plus) car 0 est compté avec les positifs. Sur 8 bits : $[-128,127]$. $[0,2^N-1]$ est l'intervalle du binaire **non signé**.""",
    ["Complément à 2"])

c.q("c4", r"""Un signal utile occupe $[0,f_{\max}]$ mais contient aussi des composantes au-delà. Que faut-il pour l'échantillonner correctement à $f_e$ ?""",
    [r"$f_e\ge2f_{\max}$ et un filtre passe-bas analogique anti-repliement **avant** le CAN", r"$f_e\ge2f_{\max}$ suffit, on filtrera numériquement après",
     r"$f_e\ge f_{\max}$ et un filtre après le CAN", r"Un filtre passe-haut avant le CAN"],
    0, r"""Shannon : $f_e\ge2f_{\max}$. Mais toute composante au-delà de $f_e/2$ se **replie** en $|f-kf_e|$ dans la bande utile, où elle devient **indiscernable** du signal : un filtre numérique ne peut plus l'enlever. Il faut donc filtrer **avant** l'échantillonnage (filtre analogique). En pratique on prend $f_e$ plus grande que $2f_{\max}$ pour relâcher la raideur du filtre.""",
    ["Shannon", "Repliement"], figure=FIG_CHAINE)

c.q("c5", r"""Rapport signal sur bruit maximal d'un CAN idéal de $N$ bits (sinusoïde pleine échelle) ?""",
    [r"$6{,}02N+1{,}76$ dB", r"$20N$ dB", r"$3N$ dB", r"$10\log N$ dB"],
    0, r"""Le bruit de quantification (pas $q$, puissance $q^2/12$) donne $\mathrm{SNR_{max}}=6{,}02N+1{,}76$ dB : **chaque bit ajoute environ 6 dB** (un facteur 2 en amplitude). 12 bits : 74 dB ; 16 bits : 98 dB.""",
    ["Quantification", "SNR"])

c.q("c6", r"""Quelle architecture de CAN choisir pour 12 bits à 400 Méch/s ?""",
    [r"Pipeline", r"Flash", r"SAR (approximations successives)", r"Sigma-delta"],
    0, r"""- **Flash** : le plus rapide mais $2^N-1$ comparateurs, soit 4095 pour 12 bits : irréaliste.
- **Pipeline** : rapide (centaines de Méch/s) avec une bonne résolution : c'est le bon choix.
- **SAR** : un bit par coup d'horloge, débit moyen (quelques Méch/s au mieux).
- **Sigma-delta** : très haute résolution mais lent (audio, mesure).""",
    ["Architectures de CAN"])

c.q("c7", r"""On exprime en dB un rapport de **tensions** puis un rapport de **puissances**. Quelles formules ?""",
    [r"$20\log\frac{V}{V_0}$ pour les tensions, $10\log\frac{P}{P_0}$ pour les puissances", r"$10\log$ dans les deux cas",
     r"$20\log$ dans les deux cas", r"$10\log$ pour les tensions, $20\log$ pour les puissances"],
    0, r"""$P\propto V^2$, donc $10\log\frac{P}{P_0}=10\log\frac{V^2}{V_0^2}=20\log\frac{V}{V_0}$ : les deux formules donnent le même nombre de dB pour la même situation. Confondre les deux est sanctionné (barème 2019 : 0). Exemple : un perturbateur 40 dB sous le signal a une amplitude 100 fois plus petite (et une puissance $10^4$ fois plus petite).""",
    ["Décibels"])

c.q("c8", r"""Un CAN à approximations successives (SAR) de $N$ bits échantillonne à $f_e$. Ordre de grandeur de sa fréquence d'horloge interne ?""",
    [r"$\approx N\,f_e$", r"$\approx f_e$", r"$\approx2^Nf_e$", r"$\approx f_e/N$"],
    0, r"""Le SAR détermine **un bit par période d'horloge**, du poids fort au poids faible (dichotomie avec un CNA et un comparateur). Il faut donc $N$ coups d'horloge par conversion, un peu plus avec la phase d'échantillonnage : $f_{\mathrm{clk}}\gtrsim Nf_e$. Le flash, lui, convertit en un coup mais avec $2^N-1$ comparateurs.""",
    ["Architectures de CAN"])

e = F.chapitre("exos", "Exercices", page=23)

e.num("e1", r"""Que vaut en décimal le mot hexadécimal non signé $\mathrm{0x001A}$ ?""",
      26, r"""$\mathrm{0x1A}=1\times16+10=26$ (A = 10).""",
      tol=0, notions=["Codage"])

e.num("e2", r"""Ce code $\mathrm{0x001A}$ sort d'un CAN 16 bits de pleine échelle $2{,}5$ V (binaire non signé). Quelle tension représente-t-il (en mV) ?""",
      0.992, r"""Pas de quantification $q=\frac{2{,}5}{2^{16}}=\frac{2{,}5}{65\,536}\approx38{,}1\ \mathrm{\mu V}$. Tension : $26\times38{,}1\ \mathrm{\mu V}\approx0{,}99$ mV, soit le plus petit signal utile (1 mV) de l'annale 2019.""",
      unite="mV", tol_rel=0.02, notions=["Quantification", "Codage"])

e.num("e3", r"""On veut un rapport signal sur bruit de quantification d'au moins 70 dB. Nombre minimal de bits du CAN ?""",
      12, r"""$N\ge\dfrac{\mathrm{SNR}-1{,}76}{6{,}02}=\dfrac{68{,}24}{6{,}02}\approx11{,}3$, on arrondit **toujours vers le haut** : 12 bits (74 dB).""",
      tol=0, notions=["SNR", "Quantification"])

e.num("e4", r"""Signal de 1 mV à 2,45 V. Dynamique en dB ?""",
      67.8, r"""Rapport de tensions : $20\log\frac{2450}{1}=20\times3{,}389\approx67{,}8$ dB.""",
      unite="dB", tol=0.2, notions=["Décibels"])

e.num("e5", r"""Même signal (dynamique 67,8 dB) : on exige un SNDR supérieur à la dynamique plus 6 dB. Nombre de bits ?""",
      12, r"""Il faut $73{,}8$ dB : $N\ge\frac{73{,}8-1{,}76}{6{,}02}=11{,}97$, donc **12 bits**. (Les 6 dB de marge coûtent un bit.)""",
      tol=0, notions=["SNR"])

e.num("e6", r"""Signal de 1 V crête à crête au maximum, à numériser avec une résolution d'au moins 10 bits **sur le signal**, par un CAN de pleine échelle 3,3 V. Nombre minimal de bits du CAN ?""",
      12, r"""Pas voulu : $\frac{1\ \mathrm{V}}{2^{10}}\approx0{,}98$ mV. Il faut $\frac{3{,}3}{2^N}\le\frac{1}{1024}$, soit $2^N\ge3379$ : $N=12$ ($2^{11}=2048$ ne suffit pas).
Le signal n'utilise qu'un tiers de la pleine échelle : on « perd » environ 1,7 bit.""",
      tol=0, notions=["Quantification"])

e.num("e7", r"""Un perturbateur est 40 dB sous un signal sinusoïdal de 1 V crête à crête. Amplitude du perturbateur (en mV) ?""",
      5, r"""40 dB sur un rapport de puissances = 20 log du rapport d'amplitudes, donc un rapport **100** en amplitude. Amplitude du signal : 0,5 V ; perturbateur : $0{,}5/100=5$ mV (10 mV crête à crête).""",
      unite="mV", tol_rel=0.01, notions=["Décibels"])

e.num("e8", r"""Échantillonnage à $f_e=400\ \mathrm{kHz}$ d'un perturbateur à 1100 kHz (non filtré). À quelle fréquence apparaît-il dans $[0, f_e/2]$ (en kHz) ?""",
      100, r"""Les images sont en $|f-kf_e|$ : $|1100-3\times400|=|1100-1200|=100$ kHz, dans la bande $[0,200]$. Il est alors indiscernable d'une vraie composante à 100 kHz.""",
      unite="kHz", tol=0, notions=["Repliement"])

e.num("e9", r"""Un oscillateur local à 2,675 GHz fuit vers un CAN qui échantillonne à $f_e=400\ \mathrm{MHz}$ (bande utile 0–200 MHz). Où se replie-t-il (en MHz) ?""",
      125, r"""$2675-6\times400=275$ MHz, qui est au-dessus de $f_e/2=200$ MHz : il se replie encore en $400-275=125$ MHz, **en pleine bande utile**. On peut aussi écrire $|2675-7\times400|=125$ MHz.""",
      unite="MHz", tol=0, notions=["Repliement"])

e.q("e10", r"""Signal utile 0–200 kHz ; perturbateurs P1 (600–800 kHz, −20 dB) et P2 (1000–1200 kHz, −30 dB), voir le spectre. On échantillonne à $f_e=400\ \mathrm{kHz}$ sans filtre. Où se retrouvent P1 et P2 ?""",
    [r"Tous les deux sur toute la bande 0–200 kHz", r"P1 sur 0–200 kHz, P2 hors de la bande utile", r"Aucun ne se replie car ils sont au-delà de $f_e$", r"P1 sur 200–400 kHz, P2 sur 0–200 kHz"],
    0, r"""Images en $|f-kf_e|$ : P1 → $|f-800|$ pour $f\in[600,800]$ donne $[0,200]$ ; P2 → $|f-1200|$ pour $f\in[1000,1200]$ donne $[0,200]$. Les deux recouvrent **toute** la bande utile, à −20 et −30 dB.
Remède : filtre anti-repliement avant le CAN, ou suréchantillonner (au-delà de 2,4 MHz).""",
    ["Repliement"], figure=FIG_BANDES)

e.q("e11", r"""Même spectre, mais $f_e=500\ \mathrm{kHz}$. Sur quel intervalle de $[0,250]$ kHz se replie P1 (600–800 kHz) ?""",
    [r"100–250 kHz", r"0–200 kHz", r"200–250 kHz seulement", r"Il ne se replie pas"],
    0, r"""$|f-500|$ pour $f\in[600,750]$ donne $[100,250]$ ; $|f-1000|$ pour $f\in[750,800]$ donne $[200,250]$. Au total, P1 occupe **100–250 kHz**, dont 100–200 kHz dans la bande utile.
(P2 : $|f-1000|$ pour $f\in[1000,1200]$ donne $[0,200]$, toute la bande.)""",
    ["Repliement"], figure=FIG_BANDES)

e.num("e12", r"""Filtre anti-repliement d'ordre 4, $f_c=250\ \mathrm{kHz}$. Atténuation (asymptotique) à 600 kHz, en dB ?""",
      30.4, r"""Ordre 4 : $80\log\frac{f}{f_c}=80\log\frac{600}{250}=80\times0{,}380\approx30{,}4$ dB. (À l'ordre 2 : 15,2 dB.)
600 kHz est la **fréquence critique** de P1 : la plus basse, donc la moins atténuée de la bande.""",
      unite="dB", tol=0.3, notions=["Filtre anti-repliement"])

e.num("e13", r"""CAN SAR à $f_e=500\ \text{kéch/s}$, bande utile 0–16 kHz. La fréquence la plus difficile à filtrer qui se replie dans la bande est $F_i=f_e-16\ \mathrm{kHz}$. Atténuation d'un passe-bas d'ordre 2 de coupure 16 kHz à $F_i$ (en dB) ?""",
      59.2, r"""$F_i=484$ kHz (la bande $500\pm16$ kHz se replie sur 0–16 kHz, et 484 kHz est sa fréquence la plus basse, donc la moins atténuée).
$40\log\frac{484}{16}=40\times1{,}481\approx59{,}2$ dB.""",
      unite="dB", tol=0.3, notions=["Filtre anti-repliement", "Repliement"])

e.num("e14", r"""Enregistrement continu pendant 24 h à 500 kéch/s, 16 bits par échantillon. Mémoire nécessaire en Go ($10^9$ octets) ?""",
      86.4, r"""$500\cdot10^3\ \text{éch/s}\times2\ \mathrm{octets}\times86\,400\ \mathrm{s}=86{,}4\cdot10^9$ octets $=86{,}4$ Go ($\approx80{,}5$ Gio, puisque $1\ \mathrm{Gio}=2^{30}$ octets). Trop pour un petit système : on n'enregistre que les blocs actifs.""",
      unite="Go", tol_rel=0.01, notions=["Mémoire"])

e.num("e15", r"""Le mot $\mathrm{0xFF9C}$ représente un entier signé en complément à 2 sur 16 bits. Lequel ?""",
      -100, r"""Bit de poids fort à 1 : négatif. Valeur $=\mathrm{0xFF9C}-2^{16}=65\,436-65\,536=-100$.
Autre méthode : complément + 1 : $\overline{\mathrm{FF9C}}=\mathrm{0063}$, $+1=\mathrm{0x0064}=100$, donc $-100$.""",
      tol=0, notions=["Complément à 2"])

e.num("e16", r"""CAN SAR 12 bits échantillonnant à 400 Hz. Ordre de grandeur de son horloge interne (en kHz) ?""",
      4.8, r"""Un bit par coup d'horloge : $12\times400=4{,}8$ kHz (un peu plus pour la phase d'échantillonnage, donc environ 5 kHz).""",
      unite="kHz", tol_rel=0.1, notions=["Architectures de CAN"])
