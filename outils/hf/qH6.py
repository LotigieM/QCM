from commun import Fichier

F = Fichier("HF_H6_Rayonnement_antennes", "h6", "H6 — Rayonnement et antennes", page=14)

FIG_DIPOLE = r"""
\begin{tikzpicture}
\draw[->,black!50] (0,-2) -- (0,2.3) node[above]{$z$};
\draw[line width=2.5pt] (0,-0.35) -- (0,0.35);
\draw[thick,domain=0:180,samples=90] plot ({1.7*sin(\x)*sin(\x)},{1.7*sin(\x)*cos(\x)});
\draw[thick,domain=0:180,samples=90] plot ({-1.7*sin(\x)*sin(\x)},{1.7*sin(\x)*cos(\x)});
\draw[black!50] (0,0) -- (40:2.2); \draw (0,0.8) arc (90:40:0.8); \node at (68:1.05) {$\vartheta$};
\node[right,font=\footnotesize] at (1.8,0) {maximum à $\vartheta=90^\circ$};
\node[right,font=\footnotesize] at (0.1,2.0) {nul sur l'axe};
\end{tikzpicture}
"""

FIG_DIAG = r"""
\begin{tikzpicture}
\begin{axis}[width=10cm,height=5cm,xlabel={$u=(W/\lambda)\sin\vartheta$},ylabel={$|F|^2$ (dB)},xmin=-3,xmax=3,ymin=-40,ymax=2,ytick={0,-3,-13.3,-23,-40},yticklabels={0,$-3$,$-13{,}3$,$-23$,$-40$},grid=major,grid style={black!15}]
\addplot[domain=-3:3,samples=400,very thick] {max(20*log10(abs(sin(deg(pi*x))/(pi*x))),-40)};
\addplot[domain=-3:3,samples=400,very thick,densely dashed] {max(20*log10(abs(cos(deg(pi*x))/(1-4*x^2))),-40)};
\node[font=\footnotesize,fill=white,inner sep=1pt] at (axis cs:2.2,-8) {(1) trait plein};
\node[font=\footnotesize,fill=white,inner sep=1pt] at (axis cs:2.2,-16) {(2) tirets};
\end{axis}
\end{tikzpicture}
"""

FIG_CORNET = r"""
\begin{tikzpicture}[scale=0.9]
\fill[black!10] (0,0.35) -- (2,0.35) -- (7,1.7) -- (7,-1.7) -- (2,-0.35) -- (0,-0.35) -- cycle;
\draw[very thick] (0,0.35) -- (2,0.35) -- (7,1.7); \draw[very thick] (0,-0.35) -- (2,-0.35) -- (7,-1.7);
\node[font=\footnotesize] at (1.0,0.6) {guide};
\draw[densely dashed] (2,0.35) -- (0.7,0) -- (2,-0.35);
\fill (0.7,0) circle (1.5pt); \node[below,font=\footnotesize] at (0.7,-0.45) {sommet};
\draw[thick] (6.8,1.65) arc[start angle=13.7,end angle=-13.7,radius=6.3];
\draw[thin] (7,1.7) -- (7,-1.7);
\draw[cote] (7.4,-1.7) -- node[right]{$W$} (7.4,1.7);
\draw[cote] (0.7,-2.1) -- node[below]{$R$} (7,-2.1);
\draw[<->] (6.78,1.25) -- (7,1.25); \node[left,font=\small] at (6.75,1.25) {$\delta$};
\node[font=\footnotesize] at (5.0,0) {front sphérique};
\end{tikzpicture}
"""

FIG_FUITE = r"""
\begin{tikzpicture}
\fill[black!10] (0,0) rectangle (7,0.6); \draw[thick] (0,0) rectangle (7,0.6);
\foreach \x in {0.6,1.4,...,6.4} \fill[white] (\x,0.48) rectangle (\x+0.3,0.6);
\draw[->,thick] (0.2,0.3) -- (1.6,0.3) node[right,font=\footnotesize]{$I\propto e^{-j\beta z}$};
\draw[->] (-0.3,-0.3) -- (7.4,-0.3) node[right]{$z$};
\foreach \x in {1.5,3.5,5.5} \draw[->,thick] (\x,0.7) -- ++(60:1.4);
\draw (4.3,0.6) -- (5.3,0.6); \draw (4.8,0.6) arc (0:60:0.5); \node[font=\small] at (5.05,0.95) {$\vartheta$};
\node[font=\footnotesize] at (3.5,2.3) {faisceau};
\end{tikzpicture}
"""

c = F.chapitre("cours", "6.0 Questions de cours")

c.q("c1", r"""Une antenne de plus grande dimension $W$ rayonne à la longueur d'onde $\lambda$. Quelles affirmations sur le **champ lointain** sont vraies ?""",
    [r"On y est pour $r>R_{FF}=2W^2/\lambda$",
     r"Le champ s'écrit $g(r)\mathbf F(\hat{\mathbf r})$ avec $g(r)=\dfrac{e^{-jk_0r}}{4\pi r}$ : onde sphérique multipliée par un diagramme",
     r"L'onde y est localement plane : $\mathbf E$ et $\mathbf H$ sont transverses et reliés par $\zeta_0$",
     r"$R_{FF}$ diminue quand l'antenne grandit",
     r"Le champ y décroît en $1/r^2$"],
    [0, 1, 2], r"""Loin de la source, les différences de trajet entre les points de l'antenne et l'observateur ne dépendent plus que de la direction : le champ se factorise en une onde sphérique $g(r)$ (décroissance en $1/r$, puissance en $1/r^2$) et un diagramme $\mathbf F(\hat{\mathbf r})$.
Critère : l'erreur de phase due à la courbure ($\approx W^2/8r$ en longueur) doit rester sous $\lambda/16$, d'où $r>2W^2/\lambda$. Une grande antenne a un champ lointain **lointain** : 1,2 m à 10 GHz donne déjà 96 m (mesures en chambre compacte).""",
    ["Champ lointain"])

c.q("c2", r"""Quel lien y a-t-il entre la distribution de courant (ou de champ sur une ouverture) et le diagramme de rayonnement $\mathbf F$ ?""",
    [r"$\mathbf F$ est la transformée de Fourier de la distribution : une source de taille $W$ donne un lobe de largeur $\approx\lambda/W$",
     r"$\mathbf F$ est égal à la distribution de courant",
     r"$\mathbf F$ ne dépend que de la puissance émise",
     r"Plus la source est grande, plus le lobe est large"],
    0, r"""Dans la direction $\hat{\mathbf r}$, chaque élément de courant contribue avec la phase $e^{+jk_0\mathbf r'\cdot\hat{\mathbf r}}$ : la somme est une transformée de Fourier spatiale, évaluée en $k_0\sin\vartheta$ (ou $k_0\cos\vartheta$ selon l'axe).
Comme en optique (diffraction par une fente) ou en traitement du signal (fenêtre et spectre), « large dans un domaine $\Leftrightarrow$ étroit dans l'autre » : une antenne directive doit être **grande devant $\lambda$**.""",
    ["Diagramme de rayonnement"])

c.q("c3", r"""Directivité $D$, gain $G$ et rendement $\eta$ d'une antenne d'impédance $Z_a=R_{rad}+R_{loss}+jX_a$. Quelles relations sont vraies ?""",
    [r"$D(\hat{\mathbf r})=\dfrac{4\pi r^2U}{P_{rad}}$ et $G(\hat{\mathbf r})=\dfrac{4\pi r^2U}{P_{in}}$",
     r"$\eta=\dfrac{G}{D}=\dfrac{R_{rad}}{R_{rad}+R_{loss}}$",
     r"Un gain faible peut venir d'une faible directivité ou de pertes",
     r"$G>D$ pour une antenne passive",
     r"$D$ dépend des pertes ohmiques de l'antenne"],
    [0, 1, 2], r"""$D$ compare l'intensité $U$ à celle d'une source isotrope qui rayonnerait la **même puissance rayonnée** ; $G$ la compare à la **puissance acceptée** à l'entrée. Comme $P_{rad}=\eta P_{in}\le P_{in}$, $G=\eta D\le D$.
Dans le modèle circuit, la puissance se partage entre $R_{rad}$ (rayonnée) et $R_{loss}$ (chaleur) : $\eta=R_{rad}/(R_{rad}+R_{loss})$. $D$ est une propriété purement géométrique du diagramme, indépendante des pertes.""",
    ["Directivité et gain"], multiple=True)

c.q("c4", r"""Diagramme d'un **dipôle élémentaire** ($\ell\ll\lambda$) orienté selon $z$ (schéma). Quelle est sa forme ?""",
    [r"Un tore : $|\mathbf E|\propto\sin\vartheta$, maximal dans le plan perpendiculaire au dipôle, nul sur son axe",
     r"Une sphère : rayonnement identique dans toutes les directions",
     r"Un lobe unique dirigé selon l'axe $z$",
     r"Maximal sur l'axe, nul dans le plan perpendiculaire"],
    0, r"""$\mathbf E=j\omega\mu I\ell\dfrac{e^{-jkr}}{4\pi r}\sin\vartheta\,\hat{\boldsymbol\vartheta}$ : seule la composante du courant **perpendiculaire** à la direction d'observation rayonne (projecteur $\mathbb I-\hat{\mathbf r}\hat{\mathbf r}$). Sur l'axe, le courant est vu « de face » et ne rayonne pas.
Aucune antenne réelle n'est isotrope ; le dipôle élémentaire a une directivité de 1,5 (1,76 dBi).""",
    ["Dipôle élémentaire", "Diagramme de rayonnement"], figure=FIG_DIPOLE)

c.q("c5", r"""On remplace une distribution **uniforme** sur une ouverture par une distribution **effilée** (cosinus, triangle…) vers les bords. Quelles conséquences ?""",
    [r"Les lobes secondaires baissent", r"Le lobe principal s'élargit", r"L'efficacité d'ouverture diminue, donc la directivité maximale aussi",
     r"Le lobe principal se rétrécit", r"La directivité maximale augmente"],
    [0, 1, 2], r"""C'est le compromis du fenêtrage en traitement du signal : couper brutalement (uniforme) crée des rebonds de sinus cardinal à $-13{,}3$ dB ; adoucir les bords les réduit ($-23$ dB pour le cosinus, $-31{,}7$ dB pour le cosinus carré) mais utilise moins bien la surface : lobe plus large ($50{,}8°\to68{,}8°\cdot\lambda/a$) et efficacité $\eta_a<1$ (0,81 pour le cosinus).
À surface donnée, la distribution uniforme donne la directivité **maximale**.""",
    ["Ouverture", "Lobes secondaires"], multiple=True)

c.q("c6", r"""Le graphe compare les diagrammes de deux ouvertures de même largeur $W$ : (1) et (2). Lequel correspond à une distribution uniforme ?""",
    [r"(1) : lobes secondaires à $-13{,}3$ dB et lobe principal le plus étroit",
     r"(2) : lobes secondaires plus bas, donc distribution uniforme",
     r"Les deux sont uniformes, seule la fréquence change",
     r"Aucun : une distribution uniforme n'a pas de lobes secondaires"],
    0, r"""La transformée de Fourier d'une porte est un sinus cardinal : premier lobe secondaire à $-13{,}3$ dB, premiers zéros en $u=\pm1$, lobe à $-3$ dB de largeur $0{,}886\lambda/W$.
(2) est le cosinus du mode TE$_{10}$ : lobes secondaires à $-23$ dB, premiers zéros en $u=\pm1{,}5$, lobe plus large. Les lobes secondaires existent dès que la distribution est tronquée.""",
    ["Ouverture", "Lobes secondaires"], figure=FIG_DIAG, melanger=False)

c.q("c7", r"""Directivité maximale d'une ouverture de surface physique $A$ et d'efficacité $\eta_a$. Quelles affirmations sont vraies ?""",
    [r"$D_{max}\simeq\dfrac{4\pi A_e}{\lambda^2}$ avec $A_e=\eta_aA$",
     r"À taille fixe, $D_{max}$ est proportionnelle à $f^2$ (+6 dB quand $f$ double)",
     r"L'aire effective relie aussi la puissance reçue à la densité de puissance incidente : $P_o=A_eU_{inc}$",
     r"$D_{max}$ ne dépend pas de la fréquence",
     r"$A_e$ est toujours égale à la surface physique"],
    [0, 1, 2], r"""$D_{max}=4\pi A_e/\lambda^2$ : la directivité compte le nombre de « cellules » $\lambda^2/4\pi$ contenues dans l'aire effective. Doubler $f$ divise $\lambda^2$ par 4 : $\times4$, soit +6 dB.
Par réciprocité, la même $A_e$ sert en réception. $A_e<A$ dès que l'éclairement n'est pas uniforme ($\eta_a$ de 0,5 à 0,8 pour une parabole).""",
    ["Aire effective", "Directivité et gain"], multiple=True)

c.q("c8", r"""Ouverture rectangulaire $a\times b$ alimentée par le mode TE$_{10}$ ($E$ en cosinus selon $x$, uniforme selon $y$). Quelle dimension pilote quelle coupe du diagramme ?""",
    [r"La coupe $\varphi=0$ (plan $xz$) dépend de la distribution selon $x$ (dimension $a$, cosinus) ; la coupe $\varphi=90°$ de la distribution selon $y$ (dimension $b$, uniforme)",
     r"Les deux coupes dépendent uniquement de la surface $ab$",
     r"La coupe $\varphi=0$ dépend de $b$",
     r"Les deux coupes ont toujours la même largeur"],
    0, r"""Pour une distribution séparable, $\mathbf F\propto\tilde E_x(k_x)\tilde E_y(k_y)$ avec $k_x=k_0\sin\vartheta\cos\varphi$ et $k_y=k_0\sin\vartheta\sin\varphi$. Dans le plan $\varphi=0$, $k_y=0$ : seul $\tilde E_x$ varie.
Dans le tableau des distributions, $a$ désigne donc la **dimension dans la coupe** considérée. Pour obtenir le même angle dans les deux plans, il faut $68{,}8\lambda/a=50{,}8\lambda/b$, d'où une ouverture plus large selon $x$.""",
    ["Ouverture"])

c.q("c9", r"""Que dit le **théorème d'équivalence** utilisé pour calculer le rayonnement d'une ouverture dans un plan métallique ?""",
    [r"On peut remplacer la source par un courant magnétique $\mathbf M_s=2\,\mathbf E\times\hat n$ sur l'ouverture : il suffit de connaître le champ électrique tangentiel",
     r"Il faut connaître le courant dans toute l'antenne",
     r"Une ouverture ne rayonne pas",
     r"Le champ rayonné est égal au champ sur l'ouverture"],
    0, r"""Le champ extérieur est entièrement déterminé par les champs tangentiels sur une surface fermée. En fermant cette surface par un conducteur parfait (le plan métallique), seul $\mathbf M_s=\mathbf E\times\hat n$ subsiste, et son image dans le plan double sa contribution.
On calcule alors le rayonnement comme pour une antenne filaire, par transformée de Fourier de $E_t$ sur l'ouverture (cornet, guide ouvert, fente, réflecteur).""",
    ["Ouverture"])

c.q("c10", r"""Antenne à onde progressive (guide à fentes, schéma) : $I\propto e^{-j\beta z}$, avec $p=\beta/k_0$. Quelles affirmations sont vraies ?""",
    [r"Le diagramme est maximal pour $\cos\vartheta=p$", r"Il faut $p<1$ (onde rapide) pour rayonner un faisceau",
     r"En changeant la fréquence, on change $p$ et donc la direction du faisceau (balayage en fréquence)",
     r"Une ligne TEM ($p=1$) rayonne un faisceau perpendiculaire à l'antenne", r"La direction du faisceau est indépendante de la fréquence"],
    [0, 1, 2], r"""$\mathbf F\propto\mathrm{sinc}\big(\pi\frac{\ell}{\lambda}(\cos\vartheta-p)\big)$ : maximum quand la phase de l'onde guidée compense le retard géométrique, $\cos\vartheta=p$. Il faut $p<1$ pour avoir une solution réelle : onde **rapide**, comme un mode TE/TM de guide.
Dans un guide, $p=\sqrt{1-(f_c/f)^2}$ dépend de $f$ : le faisceau balaye avec la fréquence (antenne à onde de fuite). Une ligne TEM ($p=1$) viserait $\vartheta=0$, et rayonne très peu (facteur $h/\lambda$).""",
    ["Onde de fuite"], figure=FIG_FUITE, multiple=True)

c.q("c11", r"""Pourquoi la directivité d'un cornet **trop court** (schéma) chute-t-elle, à ouverture $W$ égale ?""",
    [r"Le front d'onde est sphérique : le bord de l'ouverture est en retard de $\delta\simeq W^2/(8R)$, les contributions ne sont plus en phase (erreur de phase)",
     r"Parce que le mode TE$_{10}$ ne peut plus se propager",
     r"Parce que la surface de l'ouverture diminue",
     r"Parce que le cornet devient résonant"],
    0, r"""L'onde part du sommet du cornet : sur l'ouverture, la phase varie quadratiquement, avec un retard au bord $\delta\simeq W^2/8R$ (géométrie de la flèche d'un arc). Si $2\pi\delta/\lambda$ dépasse quelques dizaines de degrés, des contributions s'opposent : le lobe s'élargit et se creuse.
Remèdes : cornet long, lentille de correction de phase, ou réflecteur parabolique pour les grands gains (au-delà de 30 dB).""",
    ["Cornet"], figure=FIG_CORNET)

c.q("c12", r"""Résistance de rayonnement d'une antenne filaire courte de longueur $h$ : $R_{rad}\propto(h/\lambda)^2$. Quelle conclusion est correcte ?""",
    [r"Une antenne très courte a une $R_{rad}$ très faible, difficile à adapter et facilement dominée par les pertes : on vise $R_{rad}$ proche de $Z_c$",
     r"Il faut chercher $R_{rad}\to\infty$ pour rayonner le plus possible",
     r"$R_{rad}$ est une vraie résistance qui chauffe l'antenne",
     r"$R_{rad}$ ne dépend pas de la fréquence"],
    0, r"""$R_{rad}$ modélise la puissance **rayonnée** (pas de la chaleur). Diviser $h$ par 2 divise $R_{rad}$ par 4 : une antenne de téléphone très petite devant $\lambda$ a quelques ohms, face à une ligne de 50 Ω (forte réflexion) et à $R_{loss}$ comparable (mauvais rendement).
Ce qu'on veut, c'est $R_{rad}\approx Z_c$ et $X_a\approx0$ (résonance) : c'est pourquoi le dipôle demi-onde ($\approx73\ \Omega$) est si répandu.""",
    ["Directivité et gain", "Résistance de rayonnement"])

c.q("c13", r"""Associer chaque méthode numérique à ses caractéristiques.""",
    [r"MoM : formulation intégrale, maillage des surfaces seules, matrice pleine ; FDTD : différences finies dans le temps sur tout le volume, large bande ; FEM : tétraèdres, géométries et matériaux complexes",
     r"MoM : maillage de tout le volume ; FDTD : surfaces seules ; FEM : formulation intégrale",
     r"Les trois méthodes maillent uniquement les surfaces",
     r"FDTD : matrice pleine en $\mathcal O(N^3)$ ; MoM : aucune matrice"],
    0, r"""- **MoM** (méthode des moments) : fonction de Green, inconnues = courants sur les surfaces ; peu d'inconnues, idéal pour les structures ouvertes rayonnantes en milieu homogène, mais matrice pleine (coût $\mathcal O(N^3)$).
- **FDTD** : cellules de Yee, schéma saute-mouton en temps ; tout le volume (donc beaucoup de mémoire et des conditions absorbantes), mais pas de matrice, milieux hétérogènes et réponse large bande en une simulation.
- **FEM** : formulation variationnelle, maillage volumique adaptatif en tétraèdres, très bon pour les géométries complexes.
Règle commune : maille $<\lambda/10$.""",
    ["Méthodes numériques"], melanger=True, page=16)

e = F.chapitre("exos", "6.1 Exercices")

e.num("e1", r"""Une parabole de diamètre $W=1{,}2$ m fonctionne à 10 GHz. À partir de quelle distance est-on en champ lointain ($R_{FF}=2W^2/\lambda$) ? Réponse en m.""",
      96, r"""$\lambda=3$ cm : $R_{FF}=\dfrac{2\times1{,}44}{0{,}03}=96$ m.
Mesurer le diagramme d'une telle antenne demande donc une grande base de mesure, une chambre compacte (réflecteur qui crée une onde plane) ou une mesure en champ proche suivie d'une transformation.""",
      unite="m", tol_rel=0.01, notions=["Champ lointain"])

e.num("e2", r"""Un dipôle a $R_{rad}=73\ \Omega$ et $R_{loss}=7\ \Omega$. Quel est son rendement de rayonnement $\eta$, en % ?""",
      91.25, r"""$\eta=\dfrac{R_{rad}}{R_{rad}+R_{loss}}=\dfrac{73}{80}=0{,}9125$, soit 91 %.
Avec une directivité de 1,64 (2,15 dBi), le gain vaut $G=\eta D=1{,}50$ (1,75 dBi). Les pertes coûtent 0,4 dB.""",
      unite="%", tol=0.5, notions=["Directivité et gain"])

e.num("e3", r"""Une ouverture à distribution **uniforme** mesure $W=0{,}9$ m dans une coupe, à 10 GHz. Quel est l'angle à $-3$ dB dans cette coupe (HPBW $=50{,}8°\,\lambda/W$) ? Réponse en degrés.""",
      1.69, r"""$\lambda=0{,}03$ m, $W=30\lambda$ : HPBW $=50{,}8°/30\simeq1{,}69°$.
($50{,}8°=0{,}886$ rad : c'est la largeur du sinus cardinal à mi-puissance.) À 4 km, ce faisceau couvre environ 118 m.""",
      unite="°", tol_rel=0.02, notions=["Ouverture"])

e.num("e4", r"""Un cornet alimenté par le TE$_{10}$ a une ouverture de $a=15$ cm dans le plan H (distribution en cosinus, HPBW $=68{,}8°\,\lambda/a$), à 10 GHz. Quel est l'angle à $-3$ dB dans ce plan ?""",
      13.76, r"""$\lambda=3$ cm : HPBW $=68{,}8°\times3/15\simeq13{,}8°$.
Avec une distribution uniforme de même largeur on aurait $10{,}2°$ : le cosinus élargit le lobe mais baisse les lobes secondaires à $-23$ dB.""",
      unite="°", tol_rel=0.02, notions=["Ouverture"])

e.num("e5", r"""Une ouverture carrée uniforme ($\eta_a=1$) de $15\times15$ cm rayonne à 12 GHz. Quelle est sa directivité maximale, en dBi ?""",
      26.6, r"""$\lambda=2{,}5$ cm, $A_e=0{,}0225$ m² :
$$D_{max}=\frac{4\pi A_e}{\lambda^2}=\frac{4\pi\times0{,}0225}{6{,}25\cdot10^{-4}}\simeq452\ \Rightarrow\ 10\log_{10}452\simeq26{,}6\ \text{dBi}.$$""",
      unite="dBi", tol=0.2, notions=["Aire effective", "Directivité et gain"])

e.num("e6", r"""Une parabole de 60 cm de diamètre, d'efficacité d'ouverture $\eta_a=0{,}6$, fonctionne à 12 GHz (réception satellite). Quel est son gain, en dBi (antenne sans pertes) ?""",
      35.3, r"""$A=\pi(0{,}3)^2=0{,}283$ m², $A_e=0{,}6A=0{,}170$ m², $\lambda=2{,}5$ cm :
$$G=\frac{4\pi A_e}{\lambda^2}=\frac{4\pi\times0{,}170}{6{,}25\cdot10^{-4}}\simeq3410\ \Rightarrow\ 35{,}3\ \text{dBi}.$$
Ordre de grandeur typique d'une antenne de télévision par satellite.""",
      unite="dBi", tol=0.2, notions=["Aire effective", "Directivité et gain"])

e.q("e7", r"""On utilise la même parabole à une fréquence **double** (en supposant l'éclairement inchangé). Que deviennent sa directivité et son angle à $-3$ dB ?""",
    [r"Directivité $\times4$ (+6 dB), angle divisé par 2", r"Directivité $\times2$ (+3 dB), angle divisé par 2",
     r"Directivité inchangée", r"Directivité $\times4$, angle multiplié par 2"],
    0, r"""$D=4\pi A_e/\lambda^2$ : $\lambda$ divisée par 2, donc $D\times4$. L'angle varie en $\lambda/W$ : divisé par 2 dans chaque plan, et l'angle solide du faisceau par 4, cohérent avec $D\approx4\pi/\Omega$.
En pratique, la précision de surface du réflecteur ($\approx\lambda/16$) et l'illuminateur limitent la montée en fréquence.""",
    ["Aire effective"])

e.num("e8", r"""Un émetteur de 100 W alimente une antenne de 20 dBi. Jusqu'à quelle distance (dans l'axe) le champ efficace dépasse-t-il 20 V/m ? ($|E|^2=\zeta_0U$, $U=\dfrac{GP}{4\pi R^2}$, $\zeta_0=377\ \Omega$.) Réponse en m.""",
      27.4, r"""$|E|^2=\zeta_0\frac{GP}{4\pi R^2}\Rightarrow R=\frac1{E}\sqrt{\frac{\zeta_0GP}{4\pi}}=\frac{1}{20}\sqrt{\frac{377\times100\times100}{4\pi}}=\frac{548}{20}\simeq27{,}4$ m.
C'est le type de calcul de périmètre de sécurité autour d'une antenne. Gain et puissance jouent le même rôle dans l'axe, mais un gain plus fort concentre le champ dans un faisceau plus étroit.""",
      unite="m", tol_rel=0.02, notions=["Directivité et gain"])

e.num("e9", r"""Une antenne filaire à courant uniforme mesure 0,5 m à 3 GHz. On veut des lobes secondaires plus bas grâce à une distribution en **cosinus carré** (HPBW $=83{,}2°\lambda/\ell$, au lieu de $50{,}8°\lambda/\ell$ en uniforme) **sans élargir** le lobe principal. Quelle longueur faut-il ? Réponse en m.""",
      0.819, r"""Uniforme : HPBW $=50{,}8°\times0{,}1/0{,}5=10{,}2°$. Pour garder cet angle avec le cosinus carré :
$$83{,}2\frac{\lambda}{\ell'}=50{,}8\frac{\lambda}{\ell}\Rightarrow\ell'=0{,}5\times\frac{83{,}2}{50{,}8}\simeq0{,}82\ \text{m}.$$
On gagne $31{,}7-13{,}3=18{,}4$ dB sur les lobes secondaires, au prix d'une antenne 64 % plus longue.""",
      unite="m", tol_rel=0.02, notions=["Lobes secondaires"])

e.num("e10", r"""On dimensionne un cornet TE$_{10}$ : $D_{max}=100$ à 10 GHz, même angle à $-3$ dB dans les deux plans ($\eta_x=0{,}81$ en cosinus, $\eta_y=1$ en uniforme ; $68{,}8\lambda/W_x=50{,}8\lambda/W_y$). Quelle est la dimension $W_y$, en mm ?""",
      80.8, r"""1. $A_e=D\lambda^2/4\pi=100\times9\cdot10^{-4}/4\pi=7{,}16\cdot10^{-3}$ m².
2. $A_e=(\eta_xW_x)(\eta_yW_y)\Rightarrow W_xW_y=7{,}16\cdot10^{-3}/0{,}81=8{,}84\cdot10^{-3}$ m².
3. Égalité des angles : $W_x/W_y=68{,}8/50{,}8=1{,}354$.
4. $W_y=\sqrt{8{,}84\cdot10^{-3}/1{,}354}\simeq80{,}8$ mm et $W_x\simeq109$ mm.
Angle : $50{,}8°\times30/80{,}8\simeq18{,}9°$ dans les deux plans.""",
      unite="mm", tol_rel=0.02, notions=["Cornet", "Aire effective"], figure=FIG_CORNET)

e.num("e11", r"""Un cornet de 10 cm d'ouverture n'a que $R=20$ cm entre le sommet et l'ouverture (schéma). À 10 GHz, quelle est l'erreur de phase au bord, $2\pi\delta/\lambda$ avec $\delta\simeq W^2/(8R)$ ? Réponse en degrés.""",
      75, r"""$\delta=\dfrac{0{,}1^2}{8\times0{,}2}=6{,}25$ mm. En phase : $360°\times6{,}25/30=75°$.
C'est beaucoup trop (on vise moins de 45° environ) : les bords rayonnent presque en quadrature avec le centre, la directivité s'effondre. Il faudrait allonger le cornet (au moins deux fois) ou ajouter une lentille.""",
      unite="°", tol_rel=0.02, notions=["Cornet"], figure=FIG_CORNET)

e.num("e12", r"""Un guide à fentes est utilisé comme antenne à onde de fuite, sur son mode fondamental, à $f=1{,}25f_c$ ($p=\beta/k_0=\sqrt{1-(f_c/f)^2}$). Dans quelle direction $\vartheta$ (mesurée depuis l'axe du guide) pointe le faisceau ? Réponse en degrés.""",
      53.1, r"""$p=\sqrt{1-0{,}64}=0{,}6$, et le maximum vérifie $\cos\vartheta=p$ : $\vartheta=\arccos0{,}6\simeq53{,}1°$.
En montant en fréquence, $p\to1$ et le faisceau se rabat vers l'axe ; en descendant vers $f_c$, $p\to0$ et le faisceau se redresse vers la normale (90°) : balayage par la fréquence.""",
      unite="°", tol_rel=0.01, notions=["Onde de fuite"], figure=FIG_FUITE)

e.q("e13", r"""On divise par 2 la longueur d'une antenne filaire courte ($R_{rad}\propto(h/\lambda)^2$), les pertes ohmiques restant égales à $R_{loss}=2\ \Omega$. Avant : $R_{rad}=20\ \Omega$. Quelles affirmations sont vraies ?""",
    [r"$R_{rad}$ passe à 5 Ω", r"Le rendement passe de 91 % à 71 %", r"L'adaptation à une ligne de 50 Ω devient plus difficile",
     r"$R_{rad}$ passe à 10 Ω", r"Le rendement ne change pas car les pertes sont les mêmes"],
    [0, 1, 2], r"""$R_{rad}\propto h^2$ : divisé par 4, soit 5 Ω. Rendement : $\frac{20}{22}=91\,\%$ avant, $\frac5{7}=71\,\%$ après.
La partie réelle de 5 Ω face à 50 Ω donne une forte réflexion, et la réactance (capacitive) d'un fil court augmente aussi : la bande passante d'adaptation se réduit. C'est la difficulté fondamentale des petites antennes.""",
    ["Résistance de rayonnement", "Directivité et gain"], multiple=True)

e.num("e14", r"""Simulation FDTD à 3 GHz dans l'air avec un maillage cubique $\Delta x=\Delta y=\Delta z=\lambda/10$. Quel est le pas de temps maximal (condition de Courant $\Delta t\le\dfrac{1}{c\sqrt{\Delta x^{-2}+\Delta y^{-2}+\Delta z^{-2}}}$) ? Réponse en ps.""",
      19.2, r"""$\lambda=10$ cm, $\Delta x=1$ cm. $\sqrt{3/\Delta x^2}=\sqrt3/\Delta x$, donc
$$\Delta t\le\frac{\Delta x}{c\sqrt3}=\frac{0{,}01}{3\cdot10^8\times1{,}732}\simeq19{,}2\ \text{ps}.$$
Le schéma est explicite : si le pas de temps est trop grand, l'onde « saute » une cellule et le calcul diverge. Raffiner le maillage oblige donc aussi à réduire $\Delta t$ : le coût croît très vite.""",
      unite="ps", tol_rel=0.02, notions=["Méthodes numériques"], page=16)
