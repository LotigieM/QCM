from commun import Fichier

F = Fichier("HF_H4_Matrice_S_multiports", "h4", "H4 — Matrice S et dispositifs multiports", page=8)

FIG_QUADRIPOLE = r"""
\begin{tikzpicture}
\draw[thick] (2,0) rectangle (4.4,2); \node at (3.2,1) {$[S]$};
\draw (0,1.6) -- (2,1.6); \draw (0,0.4) -- (2,0.4);
\draw (4.4,1.6) -- (6.4,1.6); \draw (4.4,0.4) -- (6.4,0.4);
\draw[->] (0.3,1.9) -- node[above]{$a_1$} (1.6,1.9);
\draw[<-] (0.3,0.1) -- node[below]{$b_1$} (1.6,0.1);
\draw[<-] (4.8,1.9) -- node[above]{$a_2$} (6.1,1.9);
\draw[->] (4.8,0.1) -- node[below]{$b_2$} (6.1,0.1);
\node[left] at (0,1) {port 1}; \node[right] at (6.4,1) {port 2};
\end{tikzpicture}
"""

FIG_T = r"""
\begin{tikzpicture}
\draw[ligne] (0,0) -- (2.5,0); \node[left] at (0,0) {port 1};
\draw[ligne] (2.5,0) -- (2.5,1) -- (5,1); \draw[ligne] (2.5,0) -- (2.5,-1) -- (5,-1);
\node[above] at (1.2,0) {$50\ \Omega$};
\node[above] at (3.9,1) {$75\ \Omega$}; \node[below] at (3.9,-1) {$75\ \Omega$};
\node[right] at (5,1) {port 2 (adapté)}; \node[right] at (5,-1) {port 3 (adapté)};
\fill (2.5,0) circle (2pt);
\end{tikzpicture}
"""

FIG_WILK = r"""
\begin{circuitikz}
\draw[ligne] (0,0) -- (1.5,0); \node[above] at (0.6,0) {$Z_c$}; \node[left] at (0,0) {1};
\draw[ligne] (1.5,0) -- (1.5,0.9) -- (4.2,0.9); \draw[ligne] (1.5,0) -- (1.5,-0.9) -- (4.2,-0.9);
\fill[black!15] (1.9,0.78) rectangle (3.6,1.02); \fill[black!15] (1.9,-1.02) rectangle (3.6,-0.78);
\node[above] at (2.75,1.02) {$\sqrt2Z_c,\ \lambda_g/4$}; \node[below] at (2.75,-1.02) {$\sqrt2Z_c,\ \lambda_g/4$};
\draw[ligne] (4.2,0.9) -- (5.6,0.9); \draw[ligne] (4.2,-0.9) -- (5.6,-0.9);
\node[right] at (5.6,0.9) {2 ($Z_c$)}; \node[right] at (5.6,-0.9) {3 ($Z_c$)};
\draw (4.2,0.9) to[R, l_={$R$}, *-*] (4.2,-0.9);
\draw[densely dashed] (0.3,0) -- (3.55,0); \draw[densely dashed] (4.65,0) -- (6.4,0) node[right,font=\footnotesize]{plan de symétrie};
\end{circuitikz}
"""

FIG_COUPLEUR = r"""
\begin{tikzpicture}
\draw[thick] (1.5,0) rectangle (4.5,2.2);
\draw[line width=1.4pt] (1.5,1.8) -- (4.5,1.8); \draw[line width=1.4pt] (1.5,0.4) -- (4.5,0.4);
\draw (0.5,1.8) -- (1.5,1.8); \draw (4.5,1.8) -- (5.5,1.8);
\draw (0.5,0.4) -- (1.5,0.4); \draw (4.5,0.4) -- (5.5,0.4);
\node[left] at (0.5,1.8) {1 (entrée)}; \node[right] at (5.5,1.8) {2 (transmis)};
\node[left] at (0.5,0.4) {3 (couplé)}; \node[right] at (5.5,0.4) {4 (isolé)};
\draw[->] (0.6,2.1) -- (1.4,2.1);
\draw[->,densely dashed] (2.2,1.7) .. controls (2.6,1.1) .. (2.2,0.5);
\node[font=\footnotesize] at (3.4,1.1) {couplage};
\end{tikzpicture}
"""

FIG_EQUILIBRE = r"""
\begin{tikzpicture}[
  hyb/.style={draw,minimum width=1.4cm,minimum height=1.9cm,align=center},
  amp/.style={draw,regular polygon,regular polygon sides=3,shape border rotate=-90,minimum size=0.9cm,inner sep=0pt}]
\node[hyb] (H1) at (0,0) {hybride\\$90^\circ$};
\node[hyb] (H2) at (5.4,0) {hybride\\$90^\circ$};
\node[amp] (A1) at (2.7,0.6) {$A$};
\node[amp] (A2) at (2.7,-0.6) {$A$};
\draw (H1.east|-A1) -- (A1.west); \draw (A1.east) -- (H2.west|-A1);
\draw (H1.east|-A2) -- (A2.west); \draw (A2.east) -- (H2.west|-A2);
\draw (H1.west|-A1) -- ++(-0.8,0) node[left]{port 1 (entrée)};
\draw (H1.west|-A2) -- ++(-0.8,0) node[left]{port 4 : $Z_c$};
\draw (H2.east|-A1) -- ++(0.8,0) node[right]{port 2 : $Z_c$};
\draw (H2.east|-A2) -- ++(0.8,0) node[right]{port 3 (sortie)};
\node[above,font=\footnotesize] at (2.7,1.1) {$\Gamma_a$ en entrée};
\end{tikzpicture}
"""

FIG_MODES = r"""
\begin{tikzpicture}[scale=0.9]
\begin{scope}
\fill[black!10] (0,0) rectangle (4.4,0.6); \draw[thick] (0,0) -- (4.4,0);
\fill (0.9,0.6) rectangle (1.7,0.72); \fill (2.7,0.6) rectangle (3.5,0.72);
\node at (1.3,0.95) {$+$}; \node at (3.1,0.95) {$+$};
\draw[densely dashed] (2.2,-0.15) -- (2.2,1.5);
\foreach \x in {1.0,1.3,1.6} \draw[->] (\x,0.6) -- (\x,0.05);
\foreach \x in {2.8,3.1,3.4} \draw[->] (\x,0.6) -- (\x,0.05);
\node[below] at (2.2,-0.2) {mode (1) : $V_1=V_2$};
\end{scope}
\begin{scope}[xshift=5.6cm]
\fill[black!10] (0,0) rectangle (4.4,0.6); \draw[thick] (0,0) -- (4.4,0);
\fill (0.9,0.6) rectangle (1.7,0.72); \fill (2.7,0.6) rectangle (3.5,0.72);
\node at (1.3,0.95) {$+$}; \node at (3.1,0.95) {$-$};
\draw[densely dashed] (2.2,-0.15) -- (2.2,1.5);
\draw[->] (1.7,0.68) to[out=30,in=150] (2.7,0.68);
\draw[->] (1.7,0.62) -- (2.7,0.62);
\draw[->] (1.2,0.6) -- (1.2,0.05); \draw[<-] (3.2,0.6) -- (3.2,0.05);
\node[below] at (2.2,-0.2) {mode (2) : $V_1=-V_2$};
\end{scope}
\end{tikzpicture}
"""

c = F.chapitre("cours", "4.0 Questions de cours")

c.q("c1", r"""Quadripôle (schéma) décrit par $\mathbf b=S\mathbf a$. Quelles affirmations sur les ondes $a_i$, $b_i$ sont vraies ?""",
    [r"Ce sont des **ondes de puissance** : $|a_i|^2$ est la puissance incidente sur le port $i$",
     r"$a_i=\dfrac{V_i+R_{c,i}I_i}{2\sqrt{R_{c,i}}}$ et $b_i=\dfrac{V_i-R_{c,i}I_i}{2\sqrt{R_{c,i}}}$",
     r"$|S_{21}|^2$ est la fraction de la puissance entrant au port 1 qui ressort au port 2",
     r"Ce sont simplement les tensions $V_i^+$ et $V_i^-$",
     r"$S_{11}$ ne dépend pas de l'impédance de référence"],
    [0, 1, 2], r"""La normalisation par $\sqrt{R_{c,i}}$ donne $a_i$ en $\sqrt{\text{W}}$ : on peut ainsi comparer des ports d'impédances différentes (un port 50 Ω et un port 75 Ω), ce que des tensions ne permettraient pas. D'où l'interprétation directe $|S_{ij}|^2$ = rapport de puissances.
$S_{ii}$ est un coefficient de réflexion : il dépend bien de l'impédance de référence du port (50 Ω en général).""",
    ["Ondes de puissance", "Matrice S"], figure=FIG_QUADRIPOLE, multiple=True)

c.q("c2", r"""Comment mesure-t-on $S_{21}$ d'un quadripôle ?""",
    [r"On envoie une onde sur le port 1 et on mesure $b_2$, le port 2 étant fermé sur son impédance de référence ($a_2=0$)",
     r"On envoie une onde sur le port 2 et on mesure $b_1$",
     r"On court-circuite le port 2 et on mesure le courant",
     r"On laisse le port 2 en circuit ouvert"],
    0, r"""$S_{21}=\left.\dfrac{b_2}{a_1}\right|_{a_2=0}$ : indice de gauche = port de **sortie**, indice de droite = port d'**entrée**.
La condition $a_2=0$ exige qu'aucune onde ne revienne sur le port 2, donc qu'il soit fermé sur une charge **adaptée** à son impédance de référence. C'est ce qui rend les paramètres S mesurables en hyperfréquences : un c.c. ou un c.o. (paramètres Z, Y) serait difficile à réaliser proprement et pourrait faire osciller un transistor.""",
    ["Matrice S"])

c.q("c3", r"""Associer chaque propriété d'un multiport à sa traduction sur la matrice $S$.""",
    [r"Port $i$ adapté : $S_{ii}=0$ ; réciproque : $S^T=S$ ; sans pertes : $S^HS=I$",
     r"Port $i$ adapté : $S_{ii}=1$ ; réciproque : $S^HS=I$ ; sans pertes : $S^T=S$",
     r"Port $i$ adapté : $S_{ii}=0$ ; réciproque : $S^HS=I$ ; sans pertes : $\det S=0$",
     r"Port $i$ adapté : $S_{ij}=0$ ; réciproque : $S=I$ ; sans pertes : $S^T=-S$"],
    0, r"""- Adapté : pas de réflexion sur ce port quand les autres sont adaptés, $S_{ii}=0$.
- Réciproque (milieux linéaires, isotropes : pas de ferrite polarisée ni de transistor) : même transmission dans les deux sens, $S_{ij}=S_{ji}$.
- Sans pertes : la puissance sortante égale la puissance entrante pour toute excitation, $\mathbf b^H\mathbf b=\mathbf a^H\mathbf a$, soit $S^HS=I$ (matrice **unitaire**) ; en particulier chaque colonne est de norme 1 : $\sum_i|S_{ij}|^2=1$.""",
    ["Matrice S", "Réciprocité", "Sans pertes"], melanger=True)

c.q("c4", r"""Pourquoi un diviseur de puissance **3 ports** ne peut-il pas être à la fois adapté sur ses 3 ports, réciproque, sans pertes et isolé entre ses sorties ($S_{23}=0$) ?""",
    [r"Avec $S_{22}=0$ et $S_{32}=0$, la colonne 2 vaut seulement $|S_{12}|^2=1/2$, alors qu'une matrice sans pertes exige une norme 1",
     r"Parce qu'une jonction à 3 ports est forcément non réciproque",
     r"Parce que l'isolement exige un amplificateur",
     r"C'est possible avec des lignes $\lambda_g/4$"],
    0, r"""Pour un partage égal, $|S_{12}|^2=|S_{13}|^2=\frac12$ (colonne 1 de norme 1, avec $S_{11}=0$). Par réciprocité, $S_{21}$ et $S_{12}$ sont égaux. Colonne 2 : $|S_{12}|^2+|S_{22}|^2+|S_{32}|^2=\frac12+0+0\neq1$.
Il faut donc **renoncer** à une des propriétés. Le diviseur de Wilkinson renonce à « sans pertes » : une résistance entre les sorties absorbe la puissance qui entrerait par une sortie, sans rien coûter quand on attaque par le port 1. (Ce résultat est général : aucun 3 ports réciproque et sans pertes n'est adapté sur ses 3 ports.)""",
    ["Diviseur de puissance", "Sans pertes"], page=8)

c.q("c5", r"""Diviseur de **Wilkinson** (schéma) pour des ports d'impédance $Z_c$. Quelles sont les valeurs des tronçons et de la résistance ?""",
    [r"Tronçons $\lambda_g/4$ d'impédance $\sqrt2Z_c$, résistance $R=2Z_c$",
     r"Tronçons $\lambda_g/4$ d'impédance $2Z_c$, résistance $R=Z_c$",
     r"Tronçons $\lambda_g/2$ d'impédance $Z_c$, résistance $R=Z_c/2$",
     r"Tronçons $\lambda_g/4$ d'impédance $Z_c/\sqrt2$, résistance $R=\sqrt2Z_c$"],
    0, r"""Depuis le port 1, chaque branche doit présenter $2Z_c$ pour que la mise en parallèle donne $Z_c$ : transformateur $\lambda_g/4$ entre $2Z_c$ et $Z_c$, d'impédance $\sqrt{2Z_c\cdot Z_c}=\sqrt2Z_c$.
En mode impair (port 2 et 3 en opposition), le plan de symétrie est à la masse : le $\lambda_g/4$ court-circuité côté jonction présente un circuit ouvert, et le port voit seulement $R/2$ ; adaptation si $R/2=Z_c$, soit $R=2Z_c$.
Avec $Z_c=50\ \Omega$ : tronçons de 70,7 Ω, $R=100\ \Omega$.""",
    ["Wilkinson"], figure=FIG_WILK, page=9)

c.q("c6", r"""Analyse pair/impair d'un circuit symétrique. Que devient le plan de symétrie dans chaque mode ?""",
    [r"Mode pair : circuit ouvert (mur magnétique) ; mode impair : court-circuit à la masse (mur électrique)",
     r"Mode pair : court-circuit (mur électrique) ; mode impair : circuit ouvert (mur magnétique)",
     r"Circuit ouvert dans les deux modes",
     r"Le plan n'a pas de rôle particulier"],
    0, r"""- Mode **pair** ($V_2=V_3$) : par symétrie, aucun courant ne traverse le plan, qui se comporte comme un **circuit ouvert** (mur magnétique, PMC, $H$ tangentiel nul).
- Mode **impair** ($V_2=-V_3$) : la tension est antisymétrique, donc nulle sur le plan : **masse** (mur électrique, PEC, $E$ tangentiel nul). Une résistance $R$ traversant le plan devient deux $R/2$ vers la masse.
Moyen mnémotechnique : « im**pair** $\to$ **é**lectrique », l'inverse est le piège classique.""",
    ["Modes pair et impair"], page=9)

c.q("c7", r"""Lignes microstrip couplées (schéma : modes (1) et (2)). Quelles affirmations sont vraies ?""",
    [r"Le mode (2) est le mode impair ; son champ passe davantage dans l'air entre les pistes",
     r"Le mode impair est plus rapide que le mode pair en microstrip ($\varepsilon_{e,o}<\varepsilon_{e,e}$)",
     r"$Z_{c,o}<Z_{c,e}$ car la capacité du mode impair est plus grande",
     r"Les deux modes ont exactement la même vitesse en microstrip",
     r"Le plan médian est un mur électrique pour le mode (1)"],
    [0, 1, 2], r"""- Mode (1), pair : les deux pistes au même potentiel, champ surtout dans le substrat (vers la masse) ; plan médian = mur **magnétique**.
- Mode (2), impair : potentiels opposés, une partie du champ va d'une piste à l'autre **par l'air** : $\varepsilon_{e,o}<\varepsilon_{e,e}$, donc $v_o>v_e$.
- $C_o'=C_{11}'+2C_{12}'>C_e'=C_{11}'$ : $Z_{c,o}<Z_{c,e}$.
Les vitesses différentes dégradent l'isolation des coupleurs à lignes couplées en microstrip (ce qui n'arrive pas en stripline, milieu homogène).""",
    ["Lignes couplées", "Modes pair et impair"], figure=FIG_MODES, multiple=True, page=8)

c.q("c8", r"""Coupleur directionnel idéal (schéma), sans pertes, réciproque, adapté, symétrique : $S=\begin{pmatrix}0&j\beta&\alpha&0\\j\beta&0&0&\alpha\\\alpha&0&0&j\beta\\0&\alpha&j\beta&0\end{pmatrix}$. Quelles affirmations sont vraies ?""",
    [r"$\alpha^2+\beta^2=1$ : un seul paramètre libre",
     r"Quand on attaque le port 1, aucune puissance ne sort du port 4 (isolé)",
     r"Les ondes sortant des ports 2 et 3 sont déphasées de 90°",
     r"L'hybride 3 dB correspond à $\alpha=1$, $\beta=0$",
     r"Le port 3 reçoit la puissance $\beta^2$"],
    [0, 1, 2], r"""Colonne 1 : $|j\beta|^2+\alpha^2=1$. $S_{41}=0$ : le port 4 est isolé.
$S_{21}=j\beta$ et $S_{31}=\alpha$ (réels positifs) : facteur $j$, soit 90° entre les deux sorties.
Hybride 3 dB : partage égal, $\alpha=\beta=1/\sqrt2$ ($\alpha=1$ enverrait tout sur le port 3). Le port 3 reçoit $\alpha^2$, le port 2 reçoit $\beta^2$.""",
    ["Coupleur directionnel"], figure=FIG_COUPLEUR, multiple=True, page=9)

c.q("c9", r"""Amplificateur **équilibré** (schéma) : deux amplificateurs identiques de réflexion d'entrée $\Gamma_a\neq0$, encadrés par deux hybrides 90°. Pourquoi le port 1 est-il adapté ?""",
    [r"Les deux réflexions reviennent vers le port 1 en opposition de phase (elles ont traversé deux fois le bras à 90°) et s'annulent ; elles s'ajoutent vers le port 4 où une charge les absorbe",
     r"Parce que chaque amplificateur est adapté ($\Gamma_a=0$)",
     r"Parce que l'hybride absorbe toute onde réfléchie",
     r"Parce que le port 2 dissipe la moitié du signal"],
    0, r"""Le premier hybride envoie $\frac1{\sqrt2}$ et $\frac{j}{\sqrt2}$ vers les amplificateurs. Les réflexions $\frac{\Gamma_a}{\sqrt2}$ et $\frac{j\Gamma_a}{\sqrt2}$ repassent dans l'hybride :
- vers le port 1 : $\frac{\Gamma_a}{2}+j\cdot j\frac{\Gamma_a}2=0$ ;
- vers le port 4 : elles s'ajoutent, d'amplitude $|\Gamma_a|$, et sont dissipées dans $Z_c$.
Le second hybride recombine les voies en phase sur le port 3 et en opposition sur le port 2 : le gain est celui d'un amplificateur seul, avec une entrée adaptée et une redondance (si un amplificateur tombe en panne, on garde un quart de la puissance de sortie, $-6$ dB).""",
    ["Coupleur directionnel", "Amplificateur équilibré"], figure=FIG_EQUILIBRE, page=10)

c.q("c10", r"""Quelle affirmation sur un dispositif **sans pertes** est correcte ?""",
    [r"Sans pertes ne veut pas dire adapté : une jonction en T de trois lignes identiques est sans pertes mais a $|S_{11}|=1/3$",
     r"Un dispositif sans pertes est toujours adapté",
     r"Un dispositif sans pertes a forcément $S_{21}=1$",
     r"Un dispositif sans pertes est forcément non réciproque"],
    0, r"""« Sans pertes » ($S^HS=I$) dit que la puissance est **conservée**, pas qu'elle va où on le souhaite : elle peut être réfléchie.
Jonction en T de trois lignes 50 Ω (sorties adaptées) : le port 1 voit $50\parallel50=25\ \Omega$, d'où $S_{11}=\frac{25-50}{75}=-\frac13$, et $|S_{21}|^2=|S_{31}|^2=\frac{1-1/9}{2}=0{,}44$. Somme : $\frac19+0{,}44+0{,}44=1$, la conservation est vérifiée.""",
    ["Sans pertes", "Matrice S"], page=10)

e = F.chapitre("exos", "4.1 Exercices")

e.q("e1", r"""Un quadripôle a pour matrice $S=\begin{pmatrix}0{,}2&0{,}9j\\0{,}9j&0{,}2\end{pmatrix}$. Quelles propriétés possède-t-il ?""",
    [r"Il est réciproque", r"Il a des pertes", r"Il est adapté sur ses deux ports", r"Il est sans pertes", r"Il est non réciproque"],
    [0, 1], r"""- $S_{12}=S_{21}=0{,}9j$ : **réciproque**.
- Colonne 1 : $|0{,}2|^2+|0{,}9j|^2=0{,}04+0{,}81=0{,}85<1$ : 15 % de la puissance entrant au port 1 est **dissipée**.
- $S_{11}=S_{22}=0{,}2\neq0$ : non adapté ($-14$ dB de réflexion quand même).""",
    ["Matrice S", "Réciprocité", "Sans pertes"], multiple=True)

e.num("e2", r"""Un atténuateur adapté ($S_{11}=S_{22}=0$) a $|S_{21}|=0{,}5$. Quel pourcentage de la puissance incidente sur le port 1 est **dissipé** dans l'atténuateur ?""",
      75, r"""Transmis : $|S_{21}|^2=0{,}25$ ; réfléchi : $|S_{11}|^2=0$. Le reste est dissipé :
$$1-|S_{11}|^2-|S_{21}|^2=1-0-0{,}25=0{,}75=75\,\%.$$
En dB : $|S_{21}|=0{,}5$ correspond à $20\log_{10}0{,}5=-6$ dB, et non $-3$ dB (on raisonne sur le module de $S_{21}$, une grandeur en amplitude).""",
      unite="%", tol=0.5, notions=["Matrice S"])

e.num("e3", r"""Un quadripôle réciproque et **sans pertes** a $|S_{11}|=0{,}6$. Que vaut $|S_{21}|$ ?""",
      0.8, r"""Colonne 1 de norme 1 : $|S_{11}|^2+|S_{21}|^2=1\Rightarrow|S_{21}|=\sqrt{1-0{,}36}=0{,}8$.
Tout ce qui n'est pas réfléchi est transmis : 36 % réfléchi, 64 % transmis.""",
      tol=0.005, notions=["Sans pertes"])

e.num("e4", r"""Jonction en T (schéma) : une ligne de 50 Ω (port 1) se divise en deux lignes de 75 Ω, fermées sur des charges adaptées (75 Ω). Que vaut $|S_{11}|$ (référence 50 Ω) ?""",
      0.143, r"""Chaque branche adaptée présente 75 Ω au nœud ; en parallèle : $75\parallel75=37{,}5\ \Omega$.
$$|S_{11}|=\left|\frac{37{,}5-50}{37{,}5+50}\right|=\frac{12{,}5}{87{,}5}\simeq0{,}143.$$
Bien meilleur qu'avec trois lignes de 50 Ω ($1/3$), mais pas nul : pour annuler $S_{11}$ il faudrait que chaque branche présente 100 Ω (transformateurs $\lambda_g/4$ de 70,7 Ω, comme dans le Wilkinson).""",
      tol=0.003, notions=["Diviseur de puissance"], figure=FIG_T, page=8)

e.num("e5", r"""Wilkinson idéal (schéma, $R=2Z_c$). On injecte 1 W sur le port **2**, les ports 1 et 3 étant adaptés. Quelle puissance (en W) est dissipée dans la résistance $R$ ?""",
      0.5, r"""Le port 2 est adapté ($S_{22}=0$) et isolé du port 3 ($S_{32}=0$). Par réciprocité, $|S_{12}|^2=|S_{21}|^2=\frac12$ : 0,5 W ressort par le port 1.
Le reste, $1-0{,}5=0{,}5$ W, est **dissipé dans $R$** (c'est la part « mode impair » de l'excitation : $V_2=1$, $V_3=0$ se décompose en $\frac12$ pair $+\frac12$ impair).
Quand on attaque par le port 1, en revanche, les ports 2 et 3 sont au même potentiel et $R$ ne dissipe rien.""",
      unite="W", tol=0.01, notions=["Wilkinson", "Modes pair et impair"], figure=FIG_WILK, page=9)

e.q("e6", r"""On retire la résistance $R$ du Wilkinson (schéma), en gardant les tronçons $\lambda_g/4$ de $\sqrt2Z_c$. Quelles conséquences ?""",
    [r"Le port 1 reste adapté", r"Le port 2 n'est plus adapté : $|S_{22}|=1/2$", r"Les sorties 2 et 3 ne sont plus isolées",
     r"Le port 1 n'est plus adapté", r"Le circuit devient dissipatif"],
    [0, 1, 2], r"""Depuis le port 1, les ports 2 et 3 sont au même potentiel : aucun courant dans $R$, qui ne joue aucun rôle. Le port 1 reste adapté.
Depuis le port 2 : à la jonction, on voit $Z_c\parallel2Z_c=\frac23Z_c$ ; ramené par le $\lambda_g/4$ de $\sqrt2Z_c$ : $\frac{2Z_c^2}{2Z_c/3}=3Z_c$, d'où $|S_{22}|=\frac{3-1}{3+1}=\frac12$ (25 % de puissance réfléchie). Et une partie de ce qui entre par le port 2 ressort par le port 3 : plus d'isolement.
Sans $R$, le circuit est sans pertes, conformément à l'impossibilité d'un 3 ports adapté, isolé et sans pertes.""",
    ["Wilkinson"], figure=FIG_WILK, multiple=True, page=9)

e.q("e7", r"""Wilkinson pour un système en $Z_c=75\ \Omega$. Quelles valeurs choisir ?""",
    [r"Tronçons de 106 Ω ($\lambda_g/4$), $R=150\ \Omega$", r"Tronçons de 75 Ω, $R=75\ \Omega$",
     r"Tronçons de 150 Ω, $R=106\ \Omega$", r"Tronçons de 53 Ω, $R=37{,}5\ \Omega$"],
    0, r"""$\sqrt2\times75\simeq106\ \Omega$ et $R=2\times75=150\ \Omega$. La proposition D correspond à $Z_c/\sqrt2$ et $Z_c/2$, l'erreur classique de sens.""",
    ["Wilkinson"], page=9)

e.num("e8", r"""Coupleur directionnel idéal de **10 dB** : $|S_{31}|=\alpha$ avec $20\log_{10}\alpha=-10$ dB. Quelle est la perte d'insertion sur la voie directe, $-20\log_{10}|S_{21}|$, en dB ?""",
      0.46, r"""$\alpha=10^{-10/20}=0{,}316$, $\alpha^2=0{,}1$ : 10 % de la puissance est couplée.
Sans pertes : $\beta^2=1-\alpha^2=0{,}9$, donc la voie directe perd $-10\log_{10}0{,}9\simeq0{,}46$ dB.
Un coupleur faible sert à **prélever** un échantillon du signal (mesure de puissance, boucle de contrôle) sans perturber la voie principale.""",
      unite="dB", tol=0.02, notions=["Coupleur directionnel"], page=9)

e.num("e9", r"""Coupleur à lignes couplées $\lambda_g/4$ sur un système 50 Ω : $Z_0^2=Z_{c,e}Z_{c,o}$ et $\alpha=\dfrac{Z_{c,e}-Z_{c,o}}{Z_{c,e}+Z_{c,o}}$. Pour un couplage de 10 dB ($\alpha=0{,}316$), que vaut l'impédance du mode pair $Z_{c,e}$ ?""",
      69.4, r"""Avec $Z_{c,o}=Z_0^2/Z_{c,e}$ et $\rho=Z_{c,e}/Z_0$ : $\alpha=\frac{\rho-1/\rho}{\rho+1/\rho}=\frac{\rho^2-1}{\rho^2+1}$, d'où $\rho^2=\frac{1+\alpha}{1-\alpha}$.
$$Z_{c,e}=Z_0\sqrt{\frac{1+\alpha}{1-\alpha}}=50\sqrt{\frac{1{,}316}{0{,}684}}\simeq69{,}4\ \Omega,\qquad Z_{c,o}=\frac{2500}{69{,}4}\simeq36{,}0\ \Omega.$$
On vérifie $Z_{c,e}>Z_{c,o}$ (le mode impair a la plus grande capacité). Un couplage fort (3 dB) demanderait $Z_{c,e}/Z_{c,o}\approx5{,}8$, donc des pistes très proches : d'où le coupleur de Lange ou le branch-line.""",
      unite="Ω", tol_rel=0.01, notions=["Lignes couplées", "Coupleur directionnel"], page=9)

e.q("e10", r"""On injecte 1 W sur le port 1 d'un hybride 3 dB idéal (schéma du coupleur), tous les ports étant adaptés. Quelles affirmations sont vraies ?""",
    [r"0,5 W sort par le port 2 et 0,5 W par le port 3", r"Les deux sorties sont en quadrature (90°)", r"Rien ne sort par le port 4",
     r"0,5 W est réfléchi vers la source", r"Les deux sorties sont en phase"],
    [0, 1, 2], r"""$\alpha=\beta=\frac1{\sqrt2}$ : $|S_{21}|^2=|S_{31}|^2=\frac12$, soit 0,5 W chacun ; $S_{21}=\frac{j}{\sqrt2}$ et $S_{31}=\frac1{\sqrt2}$ diffèrent d'un facteur $j$ (90°) ; $S_{11}=S_{41}=0$.
Le coupleur hybride est la brique de base de l'amplificateur équilibré, des mélangeurs équilibrés et des modulateurs I/Q (grâce à la quadrature).""",
    ["Coupleur directionnel"], figure=FIG_COUPLEUR, multiple=True, page=9)

e.q("e11", r"""Amplificateur équilibré (schéma) avec $|\Gamma_a|=0{,}5$ pour chaque amplificateur. Où va la puissance réfléchie par les entrées des amplificateurs ?""",
    [r"25 % de la puissance d'entrée est dirigée vers la charge du port 4 ; rien ne revient au port 1",
     r"25 % revient au port 1",
     r"12,5 % revient au port 1 et 12,5 % va au port 4",
     r"Elle est entièrement transmise au port 3"],
    0, r"""Les réflexions vers le port 1 s'annulent (déphasage total de $180°$ entre les deux chemins), celles vers le port 4 s'additionnent avec une amplitude $|\Gamma_a|$ par rapport à l'onde d'entrée : puissance $|\Gamma_a|^2=25\,\%$ absorbée par la charge du port 4.
C'est le prix de l'entrée adaptée : cette puissance n'est pas amplifiée. On choisit souvent des amplificateurs volontairement désadaptés pour d'autres critères (bruit minimal, stabilité), l'hybride se chargeant de l'adaptation vue de l'extérieur.""",
    ["Amplificateur équilibré"], figure=FIG_EQUILIBRE, page=10)

e.q("e12", r"""Circuit symétrique : on excite le port 2 avec $V_2=1$ V et on laisse le port 3 à $V_3=0$. Quelle décomposition pair/impair ($V_2=V_e+V_o$, $V_3=V_e-V_o$) est correcte, et comment s'écrit $S_{32}$ ?""",
    [r"$V_e=V_o=0{,}5$ V ; $S_{32}=\frac12(\Gamma_e-\Gamma_o)$",
     r"$V_e=1$, $V_o=0$ ; $S_{32}=\Gamma_e$",
     r"$V_e=0{,}5$, $V_o=-0{,}5$ ; $S_{32}=\frac12(\Gamma_e+\Gamma_o)$",
     r"$V_e=V_o=1$ V ; $S_{32}=\Gamma_e\Gamma_o$"],
    0, r"""$V_e=\frac{V_2+V_3}{2}=0{,}5$ et $V_o=\frac{V_2-V_3}{2}=0{,}5$.
Chaque mode est réfléchi par son demi-circuit avec $\Gamma_e$ ou $\Gamma_o$. Ondes réfléchies : port 2, $\frac12(\Gamma_e+\Gamma_o)$ ; port 3, $\frac12(\Gamma_e-\Gamma_o)$ (le mode impair change de signe sur le port 3).
Donc $S_{22}=\frac12(\Gamma_e+\Gamma_o)$ et $S_{32}=\frac12(\Gamma_e-\Gamma_o)$ : adaptation **et** isolement exigent $\Gamma_e=\Gamma_o=0$, ce que réalise le Wilkinson.""",
    ["Modes pair et impair"], page=9)

e.num("e13", r"""Une ligne 50 Ω idéale ($S_{11}=S_{22}=0$, $S_{21}=S_{12}=e^{-j\theta}$) est fermée sur une charge de coefficient de réflexion $\Gamma_L=0{,}2$ (référence 50 Ω). Quel module de coefficient de réflexion $|\Gamma_{in}|$ mesure-t-on au port 1 ?""",
      0.2, r"""Avec la charge, $a_2=\Gamma_Lb_2$ (l'onde sortant du port 2 revient). Alors $b_2=S_{21}a_1$ et
$$b_1=S_{11}a_1+S_{12}a_2=S_{12}\Gamma_LS_{21}a_1\ \Rightarrow\ \Gamma_{in}=\Gamma_Le^{-j2\theta},\quad|\Gamma_{in}|=0{,}2.$$
On retrouve la règle des lignes : $|\Gamma|$ conservé, phase qui tourne de $2\theta$. Mais on voit aussi que $S_{11}=0$ ne garantit **pas** $\Gamma_{in}=0$ : $S_{11}$ suppose les autres ports adaptés. La formule générale est $\Gamma_{in}=S_{11}+\frac{S_{12}S_{21}\Gamma_L}{1-S_{22}\Gamma_L}$.""",
      tol=0.005, notions=["Matrice S"])
