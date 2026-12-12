from commun import Fichier

F = Fichier("HF_H2_Reflexion_impedance_ramenee", "h2", "H2 — Réflexion, impédance ramenée et TOS", page=2)

FIG_LIGNE = r"""
\begin{tikzpicture}
\draw (-0.9,1) node[left]{$Z_i\ \Rightarrow$} -- (0,1); \draw (-0.9,0) -- (0,0);
\draw[ligne] (0,1) -- (5,1); \draw[ligne] (0,0) -- (5,0);
\draw (5,1) -- (5.6,1) -- (5.6,0.8); \draw (5,0) -- (5.6,0) -- (5.6,0.2);
\draw[fill=white] (5.3,0.2) rectangle (5.9,0.8); \node[right] at (5.95,0.5) {$Z_L$};
\node at (2.5,0.5) {$Z_c$};
\draw[cote] (0,-0.4) -- node[below]{$\ell$} (5,-0.4);
\end{tikzpicture}
"""

FIG_SMITH = r"""
\begin{tikzpicture}
\def\R{2.2}
\draw (0,0) circle (\R);
\draw (-\R,0) -- (\R,0);
\draw[black!50] (\R/2,0) circle (\R/2);
\draw[black!50] (\R,0) arc (270:180:\R);
\draw[black!50] (\R,0) arc (90:180:\R);
\node[font=\footnotesize,black!60] at (1.7,-0.25) {$r=1$};
\node[font=\footnotesize,black!60] at (1.05,1.55) {$x=+1$};
\node[font=\footnotesize,black!60] at (1.05,-1.55) {$x=-1$};
\foreach \p/\n/\pos in {{(0,0)}/A/below, {(-\R,0)}/B/left, {(\R,0)}/C/right, {(0.44,0.88)}/D/above, {(0.44,-0.88)}/E/below, {(0,\R)}/F/above}
  {\fill \p circle (2pt); \node[\pos] at \p {\textbf{\n}};}
\end{tikzpicture}
"""

FIG_TOS = r"""
\begin{tikzpicture}[xscale=6, yscale=1.6]
\draw[->] (-1.05,0) -- (0.08,0) node[right]{$x$};
\draw[->] (-1.05,0) -- (-1.05,1.85) node[above]{$|V(x)|$ (V)};
\draw[very thick, domain=-1:0, samples=200] plot (\x, {sqrt(1.25-cos(720*\x))});
\draw[densely dashed] (-1.05,1.5) node[left]{$1{,}5$} -- (0,1.5);
\draw[densely dashed] (-1.05,0.5) node[left]{$0{,}5$} -- (0,0.5);
\draw (0,-0.05) -- (0,0.05); \node[below] at (0,-0.05) {charge};
\draw (-0.5,-0.05) -- (-0.5,0.05); \node[below] at (-0.5,-0.05) {$-\lambda_g/2$};
\draw (-1,-0.05) -- (-1,0.05); \node[below] at (-1,-0.05) {$-\lambda_g$};
\end{tikzpicture}
"""

FIG_INTERFACE = r"""
\begin{tikzpicture}
\draw[ligne] (0,1) -- (3,1); \draw[ligne] (0,0) -- (3,0);
\draw[line width=3pt] (3,1) -- (6,1); \draw[line width=3pt] (3,0) -- (6,0);
\node at (1.5,0.5) {$Z_1=50\ \Omega$}; \node at (4.5,0.5) {$Z_2=100\ \Omega$};
\draw[densely dashed] (3,-0.7) node[below]{plan $P$} -- (3,1.5);
\draw[->] (1.2,1.3) -- (2.7,1.3) node[midway,above]{onde (1)};
\draw[<-] (3.3,-0.3) -- (4.8,-0.3) node[right]{onde (2)};
\end{tikzpicture}
"""

FIG_PERTES = r"""
\begin{tikzpicture}
\draw (-0.5,1) -- (0,1); \draw (-0.5,0) -- (0,0); \node[left] at (-0.5,0.5) {entrée};
\draw[ligne, decorate, decoration={zigzag, amplitude=0.6pt, segment length=4pt}] (0,1) -- (6,1);
\draw[ligne] (0,0) -- (6,0);
\node at (3,0.5) {câble, $0{,}5$ dB/m};
\draw[cote] (0,-0.4) -- node[below]{$\ell=10$ m} (6,-0.4);
\draw (6,1) -- (6.4,1); \draw (6,0) -- (6.4,0); \node[right] at (6.4,0.5) {ouvert ($Z_L\to\infty$)};
\end{tikzpicture}
"""

c = F.chapitre("cours", "2.0 Questions de cours")

c.q("c1", r"""Ligne d'impédance caractéristique $Z_c$ fermée sur $Z_L$. Associer correctement le coefficient de réflexion $\Gamma_L=\dfrac{Z_L-Z_c}{Z_L+Z_c}$ à chaque charge.""",
    [r"Court-circuit : $\Gamma_L=-1$ ; circuit ouvert : $\Gamma_L=+1$ ; charge adaptée : $\Gamma_L=0$",
     r"Court-circuit : $\Gamma_L=+1$ ; circuit ouvert : $\Gamma_L=-1$ ; charge adaptée : $\Gamma_L=0$",
     r"Court-circuit : $\Gamma_L=0$ ; circuit ouvert : $\Gamma_L=1$ ; charge adaptée : $\Gamma_L=-1$",
     r"Court-circuit et circuit ouvert : $\Gamma_L=0$ car ils ne consomment pas de puissance"],
    0, r"""- Court-circuit, $Z_L=0$ : $\Gamma_L=\frac{-Z_c}{Z_c}=-1$. La tension totale est nulle à la charge : l'onde réfléchie est l'opposée de l'onde incidente.
- Circuit ouvert, $Z_L\to\infty$ : $\Gamma_L\to+1$. Le courant total est nul : comme $I\propto V^+-V^-$, il faut $V^-=V^+$.
- Charge adaptée, $Z_L=Z_c$ : $\Gamma_L=0$, aucune onde réfléchie.
c.c. et c.o. ne consomment rien : **toute** la puissance est réfléchie, $|\Gamma|=1$.""",
    ["Coefficient de réflexion"], page=3)

c.q("c2", r"""Sur une ligne **sans pertes**, comment évolue le coefficient de réflexion $\Gamma(x)=V^-(x)/V^+(x)$ quand on s'éloigne de la charge d'une longueur $\ell$ ?""",
    [r"$\Gamma=\Gamma_Le^{-j2\beta\ell}$ : module constant, phase qui tourne, période $\lambda_g/2$",
     r"$\Gamma=\Gamma_Le^{-j\beta\ell}$ : module constant, période $\lambda_g$",
     r"$\Gamma=\Gamma_Le^{-2\beta\ell}$ : le module décroît",
     r"$\Gamma$ est le même en tout point de la ligne"],
    0, r"""$V^+\propto e^{-j\beta x}$ et $V^-\propto e^{+j\beta x}$, donc $\Gamma(x)\propto e^{+j2\beta x}$. À la distance $\ell$ en amont de la charge ($x=-\ell$) : $\Gamma=\Gamma_Le^{-j2\beta\ell}$.
Le **facteur 2** vient de l'aller-retour : l'onde réfléchie a parcouru $\ell$ à l'aller et $\ell$ au retour. Un tour complet ($2\beta\ell=2\pi$) correspond à $\ell=\lambda_g/2$, alors que $V$ et $I$ ont une période $\lambda_g$.
Sans pertes, le module ne change pas : la ligne ne fait que déphaser.""",
    ["Coefficient de réflexion", "Périodicité λg/2"], page=3)

c.q("c3", r"""Quelle est l'impédance $Z_i$ vue à l'entrée d'une ligne sans pertes ($Z_c$, $k$) de longueur $\ell$ fermée sur $Z_L$ (schéma) ?""",
    [r"$Z_i=Z_c\dfrac{Z_L+jZ_c\tan k\ell}{Z_c+jZ_L\tan k\ell}$",
     r"$Z_i=Z_c\dfrac{Z_c+jZ_L\tan k\ell}{Z_L+jZ_c\tan k\ell}$",
     r"$Z_i=Z_L+jZ_c\tan k\ell$",
     r"$Z_i=Z_L$ quelle que soit $\ell$"],
    0, r"""C'est la formule de l'impédance ramenée. Contrôles rapides qui éliminent la proposition B :
- $\ell=0$ : $Z_i=Z_c\frac{Z_L}{Z_c}=Z_L$ (on voit la charge) ;
- $Z_L=Z_c$ : $Z_i=Z_c$ pour toute longueur (ligne adaptée) ;
- $Z_L=0$ : $Z_i=jZ_c\tan k\ell$ (stub en court-circuit).
La proposition C ajoute la ligne « en série » comme un composant localisé, ce qui est faux : la ligne transforme l'impédance de façon non linéaire.""",
    ["Impédance ramenée"], figure=FIG_LIGNE)

c.q("c4", r"""Quelles affirmations sur les tronçons de ligne sans pertes sont vraies ?""",
    [r"Un tronçon $\lambda_g/4$ transforme $Z_L$ en $Z_c^2/Z_L$ (inverseur d'impédance)",
     r"Un tronçon $\lambda_g/2$ est transparent : $Z_i=Z_L$",
     r"Un tronçon $\lambda_g/4$ en court-circuit se comporte comme un circuit ouvert",
     r"Un tronçon $\lambda_g/4$ en circuit ouvert se comporte comme un circuit ouvert",
     r"Un tronçon $\lambda_g/2$ transforme un court-circuit en circuit ouvert"],
    [0, 1, 2], r"""- $\lambda_g/4$ : $k\ell=\pi/2$, $\tan k\ell\to\infty$, $Z_i=Z_c\frac{jZ_c}{jZ_L}=\frac{Z_c^2}{Z_L}$. Un c.c. ($Z_L=0$) devient un c.o., un c.o. devient un c.c. (D faux).
- $\lambda_g/2$ : $\tan k\ell=0$, $Z_i=Z_L$ : on retrouve la charge (E faux : un c.c. reste un c.c.).
Sur l'abaque de Smith : $\lambda_g/4$ est un demi-tour (point diamétralement opposé), $\lambda_g/2$ un tour complet.""",
    ["Impédance ramenée", "Transformateur λ/4"], multiple=True, page=3)

c.q("c5", r"""Un tronçon de ligne sans pertes de longueur $s<\lambda_g/4$ terminé par un **court-circuit** se comporte, à son entrée, comme…""",
    [r"une inductance ($Z=jZ_c\tan\beta s$, réactance positive)", r"une capacité (réactance négative)",
     r"une résistance $Z_c$", r"un court-circuit, quelle que soit $s$"],
    0, r"""$Z_i=jZ_c\tan\beta s$ avec $0<\beta s<\pi/2$ : $\tan\beta s>0$, réactance **positive**, donc inductive.
Intuition : pour $s$ très petit, c'est une boucle de courant, donc une petite inductance $L's$ (en effet $Z_c\beta s=\omega\sqrt{L'/C'}\sqrt{L'C'}s=j\omega L's$).
Entre $\lambda_g/4$ et $\lambda_g/2$, $\tan$ est négative et le stub devient capacitif. Un stub en c.o. court est au contraire capacitif ($-jZ_c/\tan\beta s$).""",
    ["Stub"], page=3)

c.q("c6", r"""Une ligne transporte une onde incidente de puissance $P^+$ vers une charge de coefficient de réflexion $\Gamma$. Quelle puissance est absorbée par la charge (ligne sans pertes) ?""",
    [r"$P=P^+(1-|\Gamma|^2)$", r"$P=P^+(1-|\Gamma|)$", r"$P=P^+|\Gamma|^2$", r"$P=P^+(1+|\Gamma|)^2$"],
    0, r"""Les puissances se calculent avec des **modules au carré** : l'onde réfléchie emporte $|\Gamma|^2P^+$, il reste $P^+(1-|\Gamma|^2)$ pour la charge.
$P^+$ est fixée par la source et la ligne, pas par la charge. Exemple : $|\Gamma|=1/3$ ne fait perdre que $1/9\approx11\,\%$ de la puissance ; la formule en $1-|\Gamma|$ donnerait 33 %, ce qui surestime beaucoup la perte.""",
    ["Puissance", "Coefficient de réflexion"], page=3)

c.q("c7", r"""Quelles relations sur le **taux d'onde stationnaire** (TOS) $S=V_{\max}/V_{\min}$ sont vraies ?""",
    [r"$S=\dfrac{1+|\Gamma|}{1-|\Gamma|}$", r"$S\le2\iff|\Gamma|\le1/3$", r"Le courant a le même TOS que la tension",
     r"$S$ est compris entre 0 et 1", r"$S=\infty$ pour une charge adaptée"],
    [0, 1, 2], r"""$|V|=|V^+|\,|1+\Gamma(x)|$ varie entre $|V^+|(1+|\Gamma|)$ et $|V^+|(1-|\Gamma|)$, d'où $S=\frac{1+|\Gamma|}{1-|\Gamma|}\in[1,\infty[$.
- Adapté : $|\Gamma|=0$, $S=1$ (pas d'onde stationnaire) ; c.c. ou c.o. : $S=\infty$.
- $S=2\iff|\Gamma|=\frac{2-1}{2+1}=\frac13$, environ $-10$ dB : critère pratique d'adaptation.
- $|I|\propto|1-\Gamma(x)|$ a les mêmes extremums, mais **décalés** de $\lambda_g/4$ : le courant est maximal là où la tension est minimale.""",
    ["TOS", "Coefficient de réflexion"], multiple=True, page=3)

c.q("c8", r"""Deux lignes $Z_1$ et $Z_2$ sont raccordées au plan $P$. Quelle affirmation sur ce plan de référence est correcte ?""",
    [r"L'impédance est continue en $P$, mais le coefficient de réflexion vu de gauche est l'opposé de celui vu de droite",
     r"L'impédance et le coefficient de réflexion sont tous deux continus en $P$",
     r"Le coefficient de réflexion est continu en $P$, mais pas l'impédance",
     r"Ni l'impédance ni le coefficient de réflexion n'ont de sens en $P$"],
    0, r"""$V$ et $I$ sont continus au raccord (pas d'élément localisé) : $Z=V/I$ l'est aussi.
$\Gamma$, lui, se définit **par rapport à une impédance de référence** : vu de la ligne 1 vers la 2, $\Gamma=\frac{Z_2-Z_1}{Z_2+Z_1}$ ; vu de la ligne 2 vers la 1, $\Gamma=\frac{Z_1-Z_2}{Z_1+Z_2}$, l'opposé.
D'où la règle : toujours préciser la ligne de référence et le sens d'incidence.""",
    ["Plan de référence", "Coefficient de réflexion"], page=3)

c.q("c9", r"""Une ligne **avec pertes** ($\alpha\neq0$) est fermée sur une charge très désadaptée. Comment évolue $|\Gamma|$ quand on remonte vers le générateur ?""",
    [r"$|\Gamma|$ décroît en $e^{-2\alpha\ell}$ : l'entrée paraît mieux adaptée, mais la puissance est dissipée dans la ligne",
     r"$|\Gamma|$ reste constant comme sans pertes",
     r"$|\Gamma|$ augmente car les pertes réfléchissent l'onde",
     r"$|\Gamma|$ décroît en $e^{-\alpha\ell}$ et la puissance est mieux transmise à la charge"],
    0, r"""$\Gamma(-\ell)=\Gamma_Le^{-2\alpha\ell}e^{-j2\beta\ell}$ : l'onde réfléchie a été atténuée à l'aller **et** au retour, d'où le facteur $e^{-2\alpha\ell}$ sur le module.
C'est une **fausse adaptation** : le TOS mesuré à l'entrée est bon, mais la puissance n'arrive pas à la charge, elle chauffe le câble. Un câble long et dissipatif ressemble à une charge 50 Ω quel que soit ce qu'il y a au bout.""",
    ["Ligne avec pertes", "Coefficient de réflexion"], page=3)

c.q("c10", r"""Abaque de Smith (schéma). Quels points correspondent respectivement au **court-circuit**, au **circuit ouvert** et à la **charge adaptée** ?""",
    [r"B, C, A", r"C, B, A", r"A, B, C", r"B, F, A"],
    0, r"""L'abaque représente le plan complexe de $\Gamma=\frac{z-1}{z+1}$ ($z=Z/Z_c$) :
- centre A : $\Gamma=0$, $z=1$, adapté ;
- extrémité gauche B : $\Gamma=-1$, $z=0$, court-circuit ;
- extrémité droite C : $\Gamma=+1$, $z\to\infty$, circuit ouvert ;
- F (en haut du bord) : $\Gamma=j$, $z=j$, réactance pure inductive.
Le demi-plan supérieur est inductif, l'inférieur capacitif.""",
    ["Abaque de Smith"], figure=FIG_SMITH, melanger=False, page=7)

c.q("c11", r"""Sur l'abaque de Smith, que fait-on lorsqu'on se déplace sur une ligne sans pertes de la charge **vers le générateur** ?""",
    [r"On tourne autour du centre dans le sens horaire ; un tour complet correspond à $\lambda_g/2$",
     r"On tourne dans le sens trigonométrique ; un tour correspond à $\lambda_g$",
     r"On se déplace en ligne droite vers le centre",
     r"On reste sur le même point"],
    0, r"""$\Gamma_i=\Gamma_Le^{-j2\beta\ell}$ : même module (cercle centré), phase qui **diminue** quand $\ell$ augmente, donc rotation dans le sens **horaire**. Un tour vaut $2\beta\ell=2\pi$, soit $\ell=\lambda_g/2$ (les graduations du bord de l'abaque vont de 0 à 0,5 λ).
Avec des pertes, on suit une spirale qui se resserre vers le centre ($e^{-2\alpha\ell}$).""",
    ["Abaque de Smith", "Périodicité λg/2"], page=7)

c.q("c12", r"""Sur l'abaque de Smith, quel point (schéma) représente l'impédance réduite $z=1-j$ ?""",
    [r"E", r"D", r"F", r"A"],
    0, r"""$\Gamma=\frac{z-1}{z+1}=\frac{-j}{2-j}=\frac{-j(2+j)}{5}=0{,}2-0{,}4j$ : partie imaginaire négative, donc **demi-plan inférieur** (capacitif), sur le cercle $r=1$ (qui passe par le centre et par C). C'est E.
D est son symétrique, $z=1+j$ (inductif). F ($z=j$) est sur le bord : réactance pure, $r=0$.""",
    ["Abaque de Smith"], figure=FIG_SMITH, melanger=False, page=7)

e = F.chapitre("exos", "2.1 Exercices")

e.num("e1", r"""Une ligne $Z_c=50\ \Omega$ alimente une charge $Z_L=75\ \Omega$. Calculer $\Gamma_L$.""",
      0.2, r"""$$\Gamma_L=\frac{Z_L-Z_c}{Z_L+Z_c}=\frac{75-50}{75+50}=\frac{25}{125}=0{,}2.$$
$\Gamma_L>0$ car $Z_L>Z_c$ (le cas « vers le c.o. »). Puissance réfléchie : $0{,}2^2=4\,\%$, TOS $=1{,}2/0{,}8=1{,}5$.""",
      tol=0.005, notions=["Coefficient de réflexion"], page=3)

e.q("e2", r"""Ligne $Z_c=50\ \Omega$ fermée sur $Z_L=50+50j\ \Omega$. Que vaut $\Gamma_L$ ?""",
    [r"$0{,}2+0{,}4j$, $|\Gamma_L|\simeq0{,}45$", r"$0{,}5j$, $|\Gamma_L|=0{,}5$", r"$0{,}2-0{,}4j$, $|\Gamma_L|\simeq0{,}45$", r"$0$, car la partie réelle vaut 50 Ω"],
    0, r"""$z_L=1+j$, donc
$$\Gamma_L=\frac{z_L-1}{z_L+1}=\frac{j}{2+j}=\frac{j(2-j)}{(2+j)(2-j)}=\frac{1+2j}{5}=0{,}2+0{,}4j.$$
$|\Gamma_L|=\sqrt{0{,}04+0{,}16}=0{,}447$. Une partie réelle égale à $Z_c$ ne suffit pas : la réactance réfléchit aussi. La partie imaginaire positive (inductif) place le point dans la moitié haute de l'abaque.""",
    ["Coefficient de réflexion"], page=3)

e.num("e3", r"""Une charge $Z_L=25\ \Omega$ est placée au bout d'une ligne $50\ \Omega$ sans pertes. Quel est le taux d'onde stationnaire $S$ ?""",
      2, r"""$\Gamma_L=\frac{25-50}{25+50}=-\frac13$, $|\Gamma_L|=\frac13$, donc
$$S=\frac{1+1/3}{1-1/3}=\frac{4/3}{2/3}=2.$$
Raccourci pour une charge **réelle** $R$ : $S=\max(R/Z_c,\ Z_c/R)=50/25=2$.""",
      tol_rel=0.01, notions=["TOS"], page=3)

e.num("e4", r"""Une antenne d'impédance $Z_L=150\ \Omega$ est alimentée par une ligne $50\ \Omega$ sans pertes. Quel pourcentage de la puissance incidente $P^+$ est rayonné (absorbé par l'antenne) ?""",
      75, r"""$\Gamma_L=\frac{150-50}{150+50}=0{,}5$, puissance réfléchie $|\Gamma_L|^2=25\,\%$, puissance absorbée :
$$\frac{P}{P^+}=1-|\Gamma_L|^2=0{,}75=75\,\%.$$
Le TOS vaut 3. En dB, la perte par désadaptation est $-10\log_{10}(0{,}75)=1{,}25$ dB.""",
      unite="%", tol=0.5, notions=["Puissance"], page=3)

e.num("e5", r"""Un tronçon $\lambda_g/4$ d'une ligne $Z_c=50\ \Omega$ est fermé sur $Z_L=25\ \Omega$. Quelle impédance voit-on à son entrée ?""",
      100, r"""Transformateur quart d'onde : $Z_i=\dfrac{Z_c^2}{Z_L}=\dfrac{2500}{25}=100\ \Omega$.
Une charge plus petite que $Z_c$ est vue plus grande, et inversement (« inverseur »). Vérification avec $\Gamma$ : $\Gamma_L=-1/3$ ; un quart d'onde fait un demi-tour, $\Gamma_i=+1/3$, et $z_i=\frac{1+1/3}{1-1/3}=2$, soit 100 Ω.""",
      unite="Ω", tol_rel=0.01, notions=["Transformateur λ/4", "Impédance ramenée"], page=3)

e.q("e6", r"""Ligne $Z_c=50\ \Omega$ de longueur $\lambda_g/8$ fermée sur un **court-circuit**. Quelle est l'impédance d'entrée ?""",
    [r"$+j50\ \Omega$ (inductance)", r"$-j50\ \Omega$ (capacité)", r"$0\ \Omega$", r"$50\ \Omega$"],
    0, r"""$\beta\ell=\frac{2\pi}{\lambda_g}\cdot\frac{\lambda_g}{8}=\frac\pi4$, $\tan\frac\pi4=1$ :
$$Z_i=jZ_c\tan\beta\ell=+j50\ \Omega.$$
Le stub court ($<\lambda_g/4$) en c.c. est inductif. Sur l'abaque : on part de B ($z=0$) et on tourne d'un quart de tour (un huitième de λ = 1/4 de tour) dans le sens horaire, jusqu'au point $z=+j$ en haut.""",
    ["Stub", "Impédance ramenée"], page=3)

e.q("e7", r"""Une ligne $Z_c=50\ \Omega$ de longueur $\lambda_g/8$ est fermée sur $Z_L=25\ \Omega$. Que vaut l'impédance d'entrée $Z_i$ ?""",
    [r"$40+30j\ \Omega$", r"$40-30j\ \Omega$", r"$25+50j\ \Omega$", r"$100\ \Omega$"],
    0, r"""$z_L=0{,}5$ et $\tan\beta\ell=\tan\frac\pi4=1$ :
$$z_i=\frac{z_L+j}{1+jz_L}=\frac{0{,}5+j}{1+0{,}5j}=\frac{(0{,}5+j)(1-0{,}5j)}{1{,}25}=\frac{1+0{,}75j}{1{,}25}=0{,}8+0{,}6j.$$
Donc $Z_i=40+30j\ \Omega$. Contrôle avec $\Gamma$ : $\Gamma_L=-1/3$, $\Gamma_i=-\frac13e^{-j\pi/2}=\frac{j}{3}$ (demi-plan supérieur : inductif), $|\Gamma_i|=1/3$ et on vérifie $\frac{0{,}8+0{,}6j-1}{0{,}8+0{,}6j+1}=\frac{-0{,}2+0{,}6j}{1{,}8+0{,}6j}=\frac{j}{3}$.
100 Ω serait le résultat pour $\lambda_g/4$.""",
    ["Impédance ramenée"], page=3)

e.num("e8", r"""On veut réaliser une réactance $+j100\ \Omega$ avec un stub en **court-circuit** d'impédance $Z_c=50\ \Omega$. Quelle est la longueur minimale du stub, en fraction de $\lambda_g$ ?""",
      0.176, r"""$jZ_c\tan\beta s=j100\Rightarrow\tan\beta s=2\Rightarrow\beta s=\arctan2=1{,}107$ rad.
$$\frac{s}{\lambda_g}=\frac{\beta s}{2\pi}=\frac{1{,}107}{6{,}283}\simeq0{,}176.$$
On a bien $s<\lambda_g/4=0{,}25\lambda_g$ (inductif). Les autres solutions sont $0{,}176+n\times0{,}5$.""",
      unite="λg", tol=0.003, notions=["Stub"], page=3)

e.num("e9", r"""Un stub en **circuit ouvert** de $\lambda_g/8$, d'impédance $Z_c=50\ \Omega$, est utilisé à 1 GHz. À quelle capacité localisée est-il équivalent ? Réponse en pF.""",
      3.18, r"""$Z_i=-\dfrac{jZ_c}{\tan\beta s}=-\dfrac{j50}{\tan(\pi/4)}=-j50\ \Omega$.
Une capacité $C$ a pour impédance $\frac{1}{jC\omega}=-\frac{j}{C\omega}$, donc
$$C=\frac{1}{\omega\times50}=\frac{1}{2\pi\times10^9\times50}\simeq3{,}18\cdot10^{-12}\ \text{F}.$$
Attention : l'équivalence n'est exacte **qu'à 1 GHz** ; la réactance du stub ne varie pas en $1/\omega$ comme celle d'une capacité.""",
      unite="pF", tol_rel=0.02, notions=["Stub"], page=3)

e.q("e10", r"""On relève l'amplitude de la tension le long d'une ligne $Z_c=50\ \Omega$ sans pertes fermée sur une charge **réelle** (schéma : $|V|$ varie entre 0,5 et 1,5 V, minimum sur la charge). Que vaut $Z_L$ ?""",
    [r"$Z_L\simeq16{,}7\ \Omega$", r"$Z_L=150\ \Omega$", r"$Z_L=25\ \Omega$", r"$Z_L=100\ \Omega$"],
    0, r"""$S=V_{\max}/V_{\min}=1{,}5/0{,}5=3$, donc $|\Gamma_L|=\frac{S-1}{S+1}=0{,}5$.
La tension est **minimale** sur la charge : $V^+$ et $V^-$ y sont en opposition, $\Gamma_L=-0{,}5$ (charge réelle plus petite que $Z_c$). Alors
$$Z_L=Z_c\frac{1+\Gamma_L}{1-\Gamma_L}=50\times\frac{0{,}5}{1{,}5}=16{,}7\ \Omega=\frac{Z_c}{S}.$$
150 Ω ($=Z_cS$) donnerait le même TOS mais un **maximum** de tension sur la charge. On note aussi que les minimums sont espacés de $\lambda_g/2$.""",
    ["TOS", "Coefficient de réflexion"], figure=FIG_TOS)

e.q("e11", r"""Deux lignes $Z_1=50\ \Omega$ et $Z_2=100\ \Omega$ sont raccordées au plan $P$ (schéma). La ligne 2 est infinie (ou adaptée). Quels coefficients de réflexion voient l'onde (1) venant de gauche et l'onde (2) venant de droite (si la ligne 1 est adaptée) ?""",
    [r"Onde (1) : $+1/3$ ; onde (2) : $-1/3$", r"Onde (1) : $-1/3$ ; onde (2) : $+1/3$",
     r"$+1/3$ pour les deux", r"$0$ pour les deux, car l'impédance est continue en $P$"],
    0, r"""Onde (1), référence $Z_1$, charge vue $Z_2$ : $\Gamma=\frac{100-50}{100+50}=+\frac13$.
Onde (2), référence $Z_2$, charge vue $Z_1$ : $\Gamma=\frac{50-100}{50+100}=-\frac13$.
Les deux sont opposés : le signe de $\Gamma$ dépend du **sens d'incidence**. La continuité de $Z$ (D) ne signifie pas qu'il n'y a pas de réflexion : il y a une **discontinuité d'impédance caractéristique**.""",
    ["Plan de référence", "Coefficient de réflexion"], figure=FIG_INTERFACE, page=3)

e.q("e12", r"""Ligne $Z_c=50\ \Omega$ de longueur $3\lambda_g/8$ fermée sur $Z_L=100\ \Omega$. Que vaut $Z_i$ ?""",
    [r"$40+30j\ \Omega$", r"$40-30j\ \Omega$", r"$25\ \Omega$", r"$100\ \Omega$"],
    0, r"""Méthode par $\Gamma$ : $\Gamma_L=\frac{100-50}{150}=\frac13$. Avec $2\beta\ell=2\cdot\frac{2\pi}{\lambda_g}\cdot\frac{3\lambda_g}{8}=\frac{3\pi}{2}$ :
$$\Gamma_i=\tfrac13e^{-j3\pi/2}=\tfrac{j}{3},\qquad z_i=\frac{1+j/3}{1-j/3}=\frac{(1+j/3)^2}{1+1/9}=\frac{8/9+2j/3}{10/9}=0{,}8+0{,}6j.$$
$Z_i=40+30j\ \Omega$. Pour $\lambda_g/8$ on aurait trouvé $40-30j$ (rotation de $\pi/2$ seulement, $\Gamma_i=-j/3$). 25 Ω serait le résultat d'un $\lambda_g/4$.""",
    ["Impédance ramenée", "Coefficient de réflexion"], page=3)

e.num("e13", r"""Un câble de 10 m atténue de 0,5 dB/m. Il est ouvert à son extrémité (schéma). Quel module de coefficient de réflexion $|\Gamma_i|$ mesure-t-on à l'entrée ?""",
      0.316, r"""L'onde fait un aller-retour de 20 m : atténuation $20\times0{,}5=10$ dB **en amplitude** (les dB de câble s'appliquent identiquement à la tension et à la puissance).
$$|\Gamma_i|=|\Gamma_L|\,10^{-10/20}=1\times0{,}316.$$
Le TOS à l'entrée vaut $\frac{1{,}316}{0{,}684}\approx1{,}9$ : on croirait la ligne presque adaptée, alors que la charge est un circuit ouvert ! C'est la fausse adaptation par les pertes. Se tromper en n'appliquant que l'aller (5 dB) donne 0,56.""",
      tol=0.01, notions=["Ligne avec pertes", "Coefficient de réflexion"], figure=FIG_PERTES, page=3)

e.q("e14", r"""Ligne $50\ \Omega$ sans pertes. L'onde incidente a une amplitude $|V^+|=10$ V. Quelles affirmations sont vraies ?""",
    [r"Avec une charge en circuit ouvert, l'amplitude atteint 20 V à certains endroits de la ligne",
     r"Avec une charge adaptée, l'amplitude vaut 10 V partout",
     r"Avec un court-circuit, la tension est nulle tous les $\lambda_g/2$ à partir de la charge",
     r"Avec un court-circuit, la tension est nulle partout sur la ligne",
     r"Avec $|\Gamma|=0{,}5$, l'amplitude maximale vaut 12,5 V"],
    [0, 1, 2], r"""$|V(x)|=|V^+|\,|1+\Gamma(x)|$ varie entre $|V^+|(1-|\Gamma|)$ et $|V^+|(1+|\Gamma|)$.
- c.o. : $|\Gamma|=1$, maximum $2|V^+|=20$ V (**surtension** qui peut claquer un composant) ;
- adapté : $|V|=10$ V partout ;
- c.c. : nœuds de tension sur la charge puis tous les $\lambda_g/2$, mais des ventres de 20 V entre eux (D faux) ;
- $|\Gamma|=0{,}5$ : maximum $10\times1{,}5=15$ V, pas 12,5 V.""",
    ["TOS"], multiple=True, page=3)
