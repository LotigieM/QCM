from commun import Fichier

F = Fichier("HF_H8_Reseaux_antennes_images", "h8", "H8 — Réseaux d'antennes et principe des images", page=20)

FIG_ULA = r"""
\begin{tikzpicture}[scale=0.95]
\draw[->,black!50] (-0.5,0) -- (7.6,0) node[right]{$z$};
\foreach \n/\p in {0/0,1/\Delta\phi,2/2\Delta\phi,3/3\Delta\phi} {
  \fill ({1.6*\n},0) circle (3pt);
  \node[below,font=\small] at ({1.6*\n},-0.15) {$\p$};
  \draw[black!60,thick,->] ({1.6*\n},0) -- ++(60:2.6);
}
\node[font=\small] at (6.3,0.3) {$\cdots\ N$};
\draw[cote] (0,-1.0) -- node[below]{$d$} (1.6,-1.0);
\draw[densely dashed] (1.6,0) -- ($(0,0)!(1.6,0)!(60:2.6)$);
\draw[very thick] (0,0) -- ($(0,0)!(1.6,0)!(60:2.6)$);
\node[font=\small,above left] at ($(0,0)!0.5!(60:0.8)$) {$d\cos\theta$};
\draw (0.5,0) arc[start angle=0,end angle=60,radius=0.5]; \node[font=\small] at (0.62,0.2) {$\theta$};
\end{tikzpicture}
"""

FIG_AF = r"""
\begin{tikzpicture}
\begin{axis}[width=10.5cm,height=5cm,xlabel={$\theta$ ($^\circ$)},ylabel={$|\Psi|/N$ (dB)},xmin=0,xmax=180,ymin=-30,ymax=2,xtick={0,30,60,90,120,150,180},grid=major,grid style={black!15}]
\addplot[domain=0.05:179.95,samples=400,unbounded coords=jump,very thick] {max(20*log10(abs(sin(4*180*cos(x))/(8*sin(0.5*180*cos(x))))),-30)};
\addplot[domain=0.05:179.95,samples=400,unbounded coords=jump,very thick,densely dashed] {max(20*log10(abs(sin(4*180*(cos(x)-0.5))/(8*sin(0.5*180*(cos(x)-0.5))))),-30)};
\node[font=\footnotesize,fill=white,inner sep=1pt] at (axis cs:120,-3) {(A) trait plein};
\node[font=\footnotesize,fill=white,inner sep=1pt] at (axis cs:28,-3) {(B) tirets};
\end{axis}
\end{tikzpicture}
"""

FIG_LOBES = r"""
\begin{tikzpicture}
\begin{axis}[width=10.5cm,height=5cm,xlabel={$\theta$ ($^\circ$)},ylabel={$|\Psi|/N$ (dB)},xmin=0,xmax=180,ymin=-30,ymax=2,xtick={0,30,60,90,120,150,180},grid=major,grid style={black!15}]
\addplot[domain=0.05:179.95,samples=400,unbounded coords=jump,very thick] {max(20*log10(abs(sin(8*180*cos(x))/(8*sin(180*cos(x))))),-30)};
\end{axis}
\end{tikzpicture}
"""

FIG_IMAGE = r"""
\begin{tikzpicture}[scale=0.95]
\fill[pattern=north east lines,pattern color=black!50] (-0.25,-1.6) rectangle (0,1.6);
\draw[very thick] (0,-1.6) -- (0,1.6); \node[font=\small,above] at (0,1.6) {mur métallique};
\draw[ultra thick,->] (1.4,-0.5) -- (1.4,0.5); \node[font=\small,right] at (1.4,0.6) {$I$};
\draw[cote] (0,-1.0) -- node[above]{$h$} (1.4,-1.0);
\draw[->,thick] (1.6,0) -- (4.6,0) node[right,font=\small]{direction $\hat x$};
\end{tikzpicture}
"""

c = F.chapitre("cours", "8.0 Questions de cours")

c.q("c1", r"""Réseau de $N$ antennes **identiques** et de même orientation. Comment s'écrit son diagramme ?""",
    [r"$\mathbf F(\hat{\mathbf r})=\mathbf F_0(\hat{\mathbf r})\,\Psi(\hat{\mathbf r})$ : diagramme d'un élément × facteur de réseau $\Psi=\sum_nw_ne^{+jk\mathbf r_n\cdot\hat{\mathbf r}}$",
     r"La somme des diagrammes des éléments : $\mathbf F=N\mathbf F_0$",
     r"Le facteur de réseau seul, l'élément n'intervient jamais",
     r"$\mathbf F=\mathbf F_0+\Psi$"],
    0, r"""En champ lointain (Fraunhofer), la distance de l'élément $n$ vaut $r-\mathbf r_n\cdot\hat{\mathbf r}$ dans la phase et $r$ dans l'amplitude : chaque élément donne $\mathbf F_0\,w_ne^{+jk\mathbf r_n\cdot\hat{\mathbf r}}g(r)$, et $\mathbf F_0$ se met en facteur.
$\Psi$ ne dépend que des **positions** et des **pondérations** : on règle la largeur du faisceau avec $N$ et $d$, sa direction avec les phases. $\mathbf F=N\mathbf F_0$ n'est vrai que dans la direction où toutes les contributions sont en phase.""",
    ["Facteur de réseau"])

c.q("c2", r"""Réseau linéaire uniforme (ULA, schéma) : $|\Psi|=\left|\dfrac{\sin(N\xi/2)}{\sin(\xi/2)}\right|$ avec $\xi=kd\cos\theta+\Delta\phi$. Quelles affirmations sont vraies ?""",
    [r"$|\Psi|$ est maximal ($=N$) pour $\xi=0$ modulo $2\pi$", r"Il s'annule pour $\xi=2\pi n/N$ ($n\neq0$ multiple de $N$ exclu)",
     r"Il est périodique de période $2\pi$ en $\xi$", r"Il est maximal pour $\xi=\pi$", r"Le nombre d'éléments ne change pas la largeur du lobe"],
    [0, 1, 2], r"""Pour $\xi=0$, toutes les contributions sont en phase : somme $N$. Les zéros sont ceux de $\sin(N\xi/2)$ qui ne sont pas ceux de $\sin(\xi/2)$.
La périodicité $2\pi$ est la source des **lobes de réseau** : si $\xi$ balaie plus d'une période quand $\theta$ va de 0 à 180°, le maximum réapparaît. Le premier zéro en $\xi=2\pi/N$ montre que le lobe rétrécit en $1/N$.""",
    ["Facteur de réseau"], figure=FIG_ULA, multiple=True)

c.q("c3", r"""Pourquoi un ULA **sans déphasage** ($\Delta\phi=0$) rayonne-t-il perpendiculairement à son axe (broadside) ?""",
    [r"Les contributions ne sont toutes en phase que si $kd\cos\theta=0$, c'est-à-dire $\theta=90°$",
     r"Parce que chaque élément rayonne seulement à 90°",
     r"Parce que le déphasage nul pointe vers l'axe du réseau",
     r"Ce n'est vrai que pour $d=\lambda$"],
    0, r"""Dans la direction $\theta$, deux voisins ont un écart de marche $d\cos\theta$ (schéma). Sans déphasage électrique, la seule direction où cet écart est nul pour **toute** fréquence est $\theta=90°$. Pour viser ailleurs, on compense l'écart par $\Delta\phi=-kd\cos\theta_m$ (dépointage électronique).""",
    ["Facteur de réseau", "Dépointage"], figure=FIG_ULA)

c.q("c4", r"""Comment dépointe-t-on électroniquement le faisceau d'un ULA vers la direction $\theta_m$ ?""",
    [r"On applique entre voisins le déphasage $\Delta\phi=-kd\cos\theta_m$ ($w_n=e^{jn\Delta\phi}$)",
     r"On change l'espacement $d$",
     r"On applique $\Delta\phi=+kd\sin\theta_m$",
     r"On augmente $N$"],
    0, r"""On veut $\xi=kd\cos\theta_m+\Delta\phi=0$, d'où $\Delta\phi=-kd\cos\theta_m$. Le faisceau se déplace sans aucun mouvement mécanique, en quelques microsecondes : radar à balayage électronique, 5G, terminaux pour constellations en orbite basse.
Attention à la convention : ici $\theta$ est mesuré **depuis l'axe** du réseau ($\theta=90°$ = broadside).""",
    ["Dépointage"])

c.q("c5", r"""D'où viennent les **lobes de réseau** et comment les éviter quand on dépointe vers $\theta_m$ ?""",
    [r"De la périodicité $2\pi$ de $\Psi$ en $\xi$ ; on les évite avec $d<\dfrac{\lambda}{1+|\cos\theta_m|}$",
     r"Des lobes secondaires de l'élément ; on les évite avec des éléments plus directifs",
     r"Du couplage entre éléments ; on les évite avec $d>\lambda$",
     r"Ils n'apparaissent qu'en broadside"],
    0, r"""Quand $\theta$ va de 0 à 180°, $\xi$ parcourt $[-kd+\Delta\phi,\ kd+\Delta\phi]$. Si cet intervalle contient un autre multiple de $2\pi$ que 0, un second maximum, **aussi fort** que le principal, apparaît. Avec $\Delta\phi=-kd\cos\theta_m$, la condition $kd(1+|\cos\theta_m|)<2\pi$ donne $d<\lambda/(1+|\cos\theta_m|)$.
Broadside : $d<\lambda$ ; dépointage jusqu'à l'axe : $d<\lambda/2$. La condition se **durcit** quand on dépointe.""",
    ["Lobes de réseau"])

c.q("c6", r"""Largeur du lobe principal d'un ULA de $N$ éléments espacés de $d$, en broadside. Quelles affirmations sont vraies ?""",
    [r"$\alpha_V\simeq0{,}886\,\dfrac{\lambda}{Nd}$ rad : l'inverse de la longueur du réseau en longueurs d'onde",
     r"Elle vient de $\xi_{-3\,\text{dB}}\simeq2{,}78/N$, qui donne le **demi**-angle",
     r"Quand on dépointe, le lobe s'élargit (environ en $1/\sin$ de l'angle à l'axe)",
     r"Elle ne dépend que de $N$, pas de $d$",
     r"Elle est la même que celle d'un seul élément"],
    [0, 1, 2], r"""Un réseau de longueur $Nd$ se comporte comme une ouverture uniforme de même longueur : $0{,}886\lambda/(Nd)$ rad, soit $50{,}8°\lambda/(Nd)$.
$\xi_{-3\,\text{dB}}=2{,}78/N$ correspond à $\theta_m\pm\alpha_V/2$ : oublier le facteur 2 est le piège classique.
En dépointant, la longueur **projetée** du réseau, vue depuis la direction visée, diminue : le lobe s'élargit.""",
    ["Facteur de réseau"], multiple=True)

c.q("c7", r"""Le graphe montre le facteur de réseau de 8 sources isotropes espacées de $\lambda/2$, pour deux réglages (A) et (B). Quelle interprétation est correcte ?""",
    [r"(A) : broadside ($\Delta\phi=0$, maximum à 90°) ; (B) : dépointé vers $\theta_m=60°$ ($\Delta\phi=-90°$)",
     r"(A) : dépointé à 60° ; (B) : broadside",
     r"(B) présente des lobes de réseau aussi forts que le principal",
     r"Les deux réglages ont le même déphasage"],
    0, r"""(A) a son maximum à 90° : broadside. (B) a son maximum à 60° : $\Delta\phi=-\pi\cos60°=-\pi/2=-90°$.
Avec $d=\lambda/2$, la condition $d<\lambda/(1+\cos60°)=0{,}67\lambda$ est respectée : pas de lobe de réseau. On voit aussi que (B) est un peu plus large que (A) (élargissement au dépointage).""",
    ["Dépointage", "Facteur de réseau"], figure=FIG_AF, melanger=False)

c.q("c8", r"""Principe des images : une source placée devant un plan conducteur parfait (PEC) est remplacée par elle-même et son image symétrique. Quel est le signe de l'image ?""",
    [r"$-1$ pour un courant parallèle au plan, $+1$ pour un courant perpendiculaire au plan",
     r"$+1$ dans tous les cas",
     r"$-1$ dans tous les cas",
     r"$+1$ pour un courant parallèle, $-1$ pour un courant perpendiculaire"],
    0, r"""Le plan impose un champ électrique **tangentiel nul**. Un courant parallèle au plan et son image opposée créent des champs tangentiels qui s'annulent sur le plan : image $-1$. Pour un courant perpendiculaire, c'est l'image de même sens qui annule le champ tangentiel : $+1$ (c'est pourquoi un monopole vertical sur un plan de masse équivaut à un dipôle).
Le problème devient alors un réseau de **deux** sources.""",
    ["Principe des images"])

c.q("c9", r"""On réalise un réseau de **2** patchs, puis un réseau de **8** patchs (même espacement). Dans quel cas le diagramme de l'élément $F_0$ influence-t-il le plus le diagramme total ?""",
    [r"Avec 2 éléments : $\Psi$ est large, donc $F_0$ (lui aussi large) façonne fortement le produit",
     r"Avec 8 éléments, car il y a plus d'éléments",
     r"Jamais : seul le facteur de réseau compte",
     r"Dans les deux cas de la même façon"],
    0, r"""$\mathbf F=\mathbf F_0\Psi$ : si $\Psi$ est très étroit (grand $N$), $F_0$ est presque constant sur le lobe et ne joue qu'un rôle de pondération. Si $\Psi$ est large ($N$ petit), les deux facteurs ont des largeurs comparables. De même, en dépointant fortement, le lobe « glisse » sur les flancs de $F_0$ et le gain baisse : c'est un problème de co-conception élément/réseau.""",
    ["Facteur de réseau"], page=22)

e = F.chapitre("exos", "8.1 Exercices")

e.num("e1", r"""On veut un faisceau de 8° à $-3$ dB (broadside) avec des sources isotropes espacées de $\lambda/2$. En utilisant $\sin\dfrac{\alpha_V}2\simeq0{,}443\dfrac{\lambda}{Nd}$, combien faut-il d'éléments au minimum ?""",
      13, r"""$N\ge\dfrac{0{,}443}{(d/\lambda)\sin(\alpha_V/2)}=\dfrac{0{,}443}{0{,}5\times\sin4°}=\dfrac{0{,}443}{0{,}0349}=12{,}7$, donc **13** éléments (on arrondit au-dessus pour ne pas dépasser 8°).
Longueur du réseau : $13\times\lambda/2=6{,}5\lambda$.""",
      tol=0, notions=["Facteur de réseau"])

e.num("e2", r"""ULA broadside de 16 sources isotropes espacées de $\lambda/2$. Quel est l'angle à $-3$ dB, $\alpha_V\simeq0{,}886\lambda/(Nd)$, en degrés ?""",
      6.35, r"""$Nd=8\lambda$ : $\alpha_V\simeq0{,}886/8=0{,}111$ rad $\simeq6{,}35°$.
Doubler $N$ (à $d$ fixe) divise l'angle par 2 et double la directivité (+3 dB).""",
      unite="°", tol_rel=0.02, notions=["Facteur de réseau"])

e.num("e3", r"""ULA avec $d=\lambda/2$. Quel déphasage $\Delta\phi$ entre voisins faut-il pour viser $\theta_m=45°$ (angle mesuré depuis l'axe du réseau) ? Réponse en degrés (avec son signe).""",
      -127.3, r"""$\Delta\phi=-kd\cos\theta_m=-\pi\cos45°=-2{,}22$ rad $=-127{,}3°$.
Chaque élément est donc retardé de 127,3° par rapport au précédent, pour compenser l'avance géométrique $kd\cos\theta$ dans la direction visée.""",
      unite="°", tol=1, notions=["Dépointage"], figure=FIG_ULA)

e.num("e4", r"""On veut dépointer un ULA jusqu'à $\theta_m=30°$ de son axe sans lobe de réseau. Quel espacement maximal $d/\lambda$ peut-on utiliser ?""",
      0.536, r"""$d<\dfrac{\lambda}{1+|\cos30°|}=\dfrac{\lambda}{1{,}866}=0{,}536\lambda$.
Plus on dépointe loin de la normale, plus l'espacement doit être serré ; pour couvrir jusqu'à l'axe ($\theta_m=0$), il faudrait $d<\lambda/2$.""",
      unite="λ", tol=0.005, notions=["Lobes de réseau"])

e.q("e5", r"""Le graphe montre le facteur de réseau de 8 sources isotropes en broadside avec un espacement $d=\lambda$. Quelle est la bonne interprétation ?""",
    [r"Des lobes de réseau aussi forts que le principal apparaissent à 0° et 180° : avec $d=\lambda$, $\xi$ balaie $[-2\pi,2\pi]$",
     r"Le réseau est parfaitement directif à 90°",
     r"Les lobes à 0° et 180° sont des lobes secondaires à $-13$ dB",
     r"C'est le diagramme d'un seul élément"],
    0, r"""$\xi=kd\cos\theta=2\pi\cos\theta$ atteint $\pm2\pi$ en $\theta=0$ et 180° : la périodicité ramène le maximum $|\Psi|=N$, donc 0 dB.
Avec 2 fois moins d'éléments qu'à $d=\lambda/2$ pour la même largeur de lobe, l'économie semble intéressante, mais le réseau devient inutilisable en radar ou en télécoms (échos et interférences venant de directions parasites).""",
    ["Lobes de réseau"], figure=FIG_LOBES, melanger=False)

e.q("e6", r"""On veut un ULA **end-fire** (faisceau selon l'axe, $\theta_m=0$). Quelles affirmations sont vraies ?""",
    [r"Il faut $\Delta\phi=-kd$", r"Avec $d=\lambda/2$, un lobe arrière aussi fort que le principal apparaît en $\theta=180°$",
     r"On utilise plutôt $d=\lambda/4$, soit $\Delta\phi=-90°$", r"$d=\lambda$ convient", r"Aucun déphasage n'est nécessaire"],
    [0, 1, 2], r"""$\xi=kd(\cos\theta-1)\in[-2kd,0]$. Avec $d=\lambda/2$, $\xi$ atteint $-2\pi$ en $\theta=180°$ : lobe de réseau arrière. Il faut $2kd<2\pi$, soit $d<\lambda/2$ ; avec $d=\lambda/4$ : $\Delta\phi=-\pi/2$.
Le lobe end-fire est plus large qu'en broadside pour la même longueur (antennes Yagi, réseaux de fentes axiaux).""",
    ["Dépointage", "Lobes de réseau"], multiple=True)

e.num("e7", r"""Un petit dipôle est placé parallèlement à un mur métallique, à la distance $h$ (schéma), à 5,8 GHz. Quelle valeur minimale de $h$ maximise le rayonnement perpendiculaire au mur ? Réponse en mm.""",
      12.9, r"""Dipôle + image de signe $-1$ à $2h$ : dans la direction $\hat x$, $|F|\propto|e^{jkh}-e^{-jkh}|=2|\sin(2\pi h/\lambda)|$, maximal pour $h=\lambda/4$.
$\lambda=3\cdot10^8/5{,}8\cdot10^9=51{,}7$ mm, donc $h=12{,}9$ mm.
Interprétation : l'aller-retour vers le mur ($2h=\lambda/2$) et le signe $-1$ de la réflexion se compensent ($\pi+\pi$) : l'onde réfléchie repart en phase avec l'onde directe. C'est le principe du réflecteur plan des antennes panneaux.""",
      unite="mm", tol_rel=0.02, notions=["Principe des images"], figure=FIG_IMAGE)

e.q("e8", r"""Même dispositif (dipôle parallèle à un mur métallique), mais avec $h=\lambda/2$. Qu'observe-t-on ?""",
    [r"Un zéro de rayonnement perpendiculairement au mur et des maxima de biais", r"Un maximum perpendiculaire au mur, deux fois plus fort qu'avec $h=\lambda/4$",
     r"Aucun rayonnement dans aucune direction", r"Le même diagramme qu'avec $h=\lambda/4$"],
    0, r"""$|F(\hat x)|\propto|\sin(2\pi h/\lambda)|=|\sin\pi|=0$ : l'onde réfléchie revient en opposition de phase. Dans les directions obliques, la différence de marche $2h\cos\phi$ change et des maxima apparaissent de biais. Plus $h$ augmente, plus le diagramme se découpe en lobes (réseau à deux éléments espacés de $2h$).""",
    ["Principe des images"], figure=FIG_IMAGE)

e.num("e9", r"""ULA broadside de 8 sources isotropes, $d=\lambda/2$. Où se trouve le premier zéro du diagramme, mesuré depuis l'axe du réseau ($\xi=kd\cos\theta=2\pi/N$) ? Réponse en degrés.""",
      75.5, r"""$\pi\cos\theta=2\pi/8\Rightarrow\cos\theta=0{,}25\Rightarrow\theta=75{,}5°$, soit 14,5° de part et d'autre de la normale.
La largeur entre premiers zéros (29°) vaut environ $2\lambda/(Nd)$ rad, à comparer à la largeur à $-3$ dB $0{,}886\lambda/(Nd)\approx12{,}7°$.""",
      unite="°", tol_rel=0.01, notions=["Facteur de réseau"])

e.q("e10", r"""Quatre éléments identiques alimentés en phase, chacun avec la même puissance $P$. Dans la direction broadside, comparé à un seul élément alimenté par $P$, quelles affirmations sont vraies ?""",
    [r"Le champ est multiplié par 4", r"L'intensité rayonnée $U$ est multipliée par 16",
     r"La puissance totale n'étant que $\times4$, la directivité dans l'axe est multipliée par environ 4", r"L'intensité est multipliée par 4 seulement", r"Le gain du réseau est 16 fois celui d'un élément"],
    [0, 1, 2], r"""En broadside, $|\Psi|=N=4$ : champ $\times4$, intensité $\propto|E|^2$, donc $\times16$. Mais on injecte $4P$ : le gain (rapport intensité/puissance) n'augmente que d'un facteur $16/4=4$ (+6 dB), si l'espacement est d'environ $\lambda/2$ (couplage négligé). Le reste de l'espace reçoit moins : la puissance est redistribuée, pas créée.""",
    ["Facteur de réseau"], multiple=True)
