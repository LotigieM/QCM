from commun import Fichier

F = Fichier("HF_H3_Adaptation", "h3", "H3 — Adaptation d'impédance", page=5)

FIG_QUART = r"""
\begin{tikzpicture}
\draw[ligne] (0,0.9) -- (3,0.9); \draw[ligne] (0,0) -- (3,0);
\node at (1.5,0.45) {$Z_0$};
\draw[ligne] (3,0.9) -- (6.2,0.9); \draw[ligne] (3,0) -- (6.2,0);
\fill[black!12] (3,0.05) rectangle (6.2,0.85); \node at (4.6,0.45) {$Z_c'$};
\draw (6.2,0.9) -- (7,0.9) -- (7,0.75); \draw (6.2,0) -- (7,0) -- (7,0.15);
\draw[fill=white] (6.75,0.15) rectangle (7.25,0.75); \node[right] at (7.3,0.45) {$R_L$};
\draw[cote] (3,1.25) -- node[above]{$\ell=\lambda_g/4$} (6.2,1.25);
\draw[densely dashed] (3,-0.2) -- (3,1.1); \draw[densely dashed] (6.2,-0.2) -- (6.2,1.1);
\node[below] at (3,-0.2) {$\Gamma_1$}; \node[below] at (6.2,-0.2) {$\Gamma_2$};
\end{tikzpicture}
"""

FIG_STUB = r"""
\begin{tikzpicture}
\draw[ligne] (0,0.8) -- (2.4,0.8); \draw[ligne] (0,0) -- (2.4,0); \node at (1.2,0.4) {$Z_c$};
\fill[black!12] (2.4,0.05) rectangle (5.2,0.75);
\draw[ligne] (2.4,0.8) -- (5.2,0.8); \draw[ligne] (2.4,0) -- (5.2,0); \node at (3.8,0.4) {$Z_c'$};
\draw[cote] (2.4,1.15) -- node[above]{$\lambda_g/4$} (5.2,1.15);
\draw (5.2,0.8) -- (6.6,0.8) -- (6.6,0.65); \draw (5.2,0) -- (6.6,0) -- (6.6,0.15);
\draw[fill=white] (6.35,0.15) rectangle (6.85,0.65); \node[right] at (6.9,0.4) {$Z_a$};
\draw[ligne] (5.6,0.8) -- (5.6,2.4); \draw[ligne] (6.1,0.8) -- (6.1,2.4);
\node[right,font=\footnotesize] at (6.15,2.3) {c.c. ou c.o.};
\draw[cote] (5.35,0.85) -- node[left]{$s$} (5.35,2.4);
\node[below] at (0,-0.05) {$Z_i$}; \node[below] at (5.4,-0.05) {$Z_L$};
\end{tikzpicture}
"""

FIG_SINGLE = r"""
\begin{tikzpicture}
\draw[ligne] (0,0.8) -- (5.6,0.8); \draw[ligne] (0,0) -- (5.6,0); \node at (0.9,0.4) {$Z_c$};
\draw (5.6,0.8) -- (6.2,0.8) -- (6.2,0.65); \draw (5.6,0) -- (6.2,0) -- (6.2,0.15);
\draw[fill=white] (5.95,0.15) rectangle (6.45,0.65); \node[right] at (6.5,0.4) {$Z_a$};
\draw[ligne] (2.2,0.8) -- (2.2,2.4); \draw[ligne] (2.7,0.8) -- (2.7,2.4); \draw[line width=1.6pt] (2.2,2.4) -- (2.7,2.4);
\node[right,font=\footnotesize] at (2.75,2.3) {c.c.};
\draw[cote] (1.95,0.85) -- node[left]{$s$} (1.95,2.4);
\draw[cote] (2.45,-0.35) -- node[below]{$\ell$} (5.6,-0.35);
\draw[densely dashed] (2.45,-0.2) -- (2.45,0.8);
\end{tikzpicture}
"""

FIG_BANDE = r"""
\begin{tikzpicture}[xscale=3.2, yscale=6]
\draw[->] (0,0) -- (2.1,0) node[right]{$f/f_c$};
\draw[->] (0,0) -- (0,0.78) node[above]{$|\Gamma|$};
\draw[very thick, domain=0:2, samples=150] plot (\x, {(2/3)*abs(cos(90*\x))});
\draw[very thick, densely dashed, domain=0:2, samples=150] plot (\x, {(0.6)*(cos(90*\x))^2});
\draw[densely dotted] (0,0.1) node[left]{$0{,}1$} -- (2,0.1);
\foreach \t in {0.5,1,1.5,2} {\draw (\t,0) -- (\t,-0.012) node[below]{\t};}
\draw[<-] (0.5,0.471) -- (0.7,0.56) node[right,font=\footnotesize]{(a)};
\draw[<-] (0.4,0.393) -- (0.2,0.22) node[below,font=\footnotesize]{(b)};
\end{tikzpicture}
"""

c = F.chapitre("cours", "3.0 Questions de cours")

c.q("c1", r"""Un transformateur quart d'onde d'impédance $Z_c'$ relie une ligne $Z_0$ à une charge $R_L$ (schéma). Quelles affirmations sont vraies ?""",
    [r"L'adaptation est obtenue pour $Z_c'=\sqrt{Z_0R_L}$",
     r"Il n'adapte que des charges **réelles**",
     r"L'adaptation n'est parfaite qu'à la fréquence où $\ell=\lambda_g/4$",
     r"$Z_c'=\dfrac{Z_0+R_L}{2}$",
     r"Il adapte n'importe quelle charge complexe si l'on choisit $Z_c'$ complexe"],
    [0, 1, 2], r"""L'impédance ramenée par un quart d'onde vaut $Z_i=\frac{(Z_c')^2}{R_L}$ ; on impose $Z_i=Z_0$, d'où la **moyenne géométrique** $Z_c'=\sqrt{Z_0R_L}$ (pas arithmétique).
Pour une charge complexe, il faudrait $Z_c'$ complexe, c'est-à-dire une ligne **avec pertes** finement réglée : irréalisable proprement et dissipatif. On rend d'abord la charge réelle (stub, ou tronçon de ligne qui amène $Z$ sur l'axe réel).
La condition $\ell=\lambda_g/4$ ne vaut qu'à une fréquence $f_c$ : l'adaptation est à bande limitée.""",
    ["Transformateur λ/4"], figure=FIG_QUART, multiple=True)

c.q("c2", r"""Pourquoi le transformateur $\lambda_g/4$ adapte-t-il, du point de vue des ondes (schéma : réflexions $\Gamma_1$ et $\Gamma_2$ aux deux interfaces) ?""",
    [r"$\Gamma_1=\Gamma_2$, et la seconde réflexion revient avec un retard d'un aller-retour $2\beta\ell=\pi$ : les deux s'annulent (interférence destructive)",
     r"Le tronçon absorbe l'onde réfléchie",
     r"Il n'y a aucune réflexion aux interfaces car $Z_c'$ est la moyenne de $Z_0$ et $R_L$",
     r"$\Gamma_1=-\Gamma_2$ et les deux réflexions arrivent en phase"],
    0, r"""Avec $Z_c'=\sqrt{Z_0R_L}$ :
$$\Gamma_1=\frac{Z_c'-Z_0}{Z_c'+Z_0}=\frac{\sqrt{R_L}-\sqrt{Z_0}}{\sqrt{R_L}+\sqrt{Z_0}}=\frac{R_L-Z_c'}{R_L+Z_c'}=\Gamma_2.$$
La réflexion sur la charge fait un aller-retour dans le tronçon : déphasage $2\beta\ell=\pi$ à $f_c$. En petites réflexions, $\Gamma\simeq\Gamma_1+\Gamma_2e^{-j\pi}=\Gamma_1-\Gamma_2=0$.
Il y a donc bien des réflexions à chaque interface : c'est leur **somme** qui s'annule. Le tronçon est sans pertes, il n'absorbe rien.""",
    ["Transformateur λ/4", "Interférences"], figure=FIG_QUART)

c.q("c3", r"""Pour un transformateur $\lambda_g/4$ : $\Gamma(\omega)=\dfrac{\Gamma_1+\Gamma_2e^{-j2\beta\ell}}{1+\Gamma_1\Gamma_2e^{-j2\beta\ell}}$. Que représentent numérateur et dénominateur ?""",
    [r"Numérateur : première réflexion + seconde réflexion retardée d'un aller-retour ; dénominateur : réflexions multiples piégées dans le tronçon",
     r"Numérateur : réflexions multiples ; dénominateur : réflexion directe",
     r"Numérateur : onde transmise ; dénominateur : onde incidente",
     r"Le dénominateur traduit les pertes de la ligne"],
    0, r"""En petites réflexions, $\Gamma\simeq\Gamma_1+\Gamma_2e^{-j2\beta\ell}$ : c'est le **numérateur**, somme des deux premiers échos.
Le dénominateur se développe en série :
$$\frac1{1+\Gamma_1\Gamma_2e^{-j2\beta\ell}}=\sum_{n\ge0}(-\Gamma_1\Gamma_2)^ne^{-j2n\beta\ell},$$
chaque terme étant un écho supplémentaire après $n$ allers-retours dans la section : c'est une **résonance** (cavité entre deux discontinuités). Il n'y a aucune perte dans ce modèle.""",
    ["Transformateur λ/4", "Analyse temporelle"])

c.q("c4", r"""Pourquoi la bande passante d'un transformateur $\lambda_g/4$ est-elle d'autant plus **étroite** que la charge est désadaptée ($R_L$ loin de $Z_0$) ?""",
    [r"Car $|\Gamma(\omega)|\simeq\pi|\Gamma_1|\Delta\omega/\omega_c$ : à écart de fréquence égal, les réflexions $\Gamma_1$ et $\Gamma_2$, plus fortes, se compensent moins bien",
     r"Car le tronçon devient plus long",
     r"Car $Z_c'$ devient complexe",
     r"La bande passante ne dépend pas de la charge"],
    0, r"""Hors de $f_c$, l'annulation $\Gamma_1-\Gamma_2$ devient imparfaite : $|\Gamma|\simeq2|\Gamma_1|\,|\cos\frac{\pi f}{2f_c}|\simeq\pi|\Gamma_1|\frac{\Delta\omega}{\omega_c}$.
L'erreur est **proportionnelle à $|\Gamma_1|$** : plus les réflexions individuelles sont grandes, plus un petit déphasage parasite laisse un résidu important. Pour une tolérance $\Gamma_m$ donnée, $\frac{\Delta\omega}{\omega_c}\simeq\frac{\Gamma_m}{\pi|\Gamma_1|}$ diminue quand $|\Gamma_1|$ augmente. La longueur, elle, vaut toujours $\lambda_g/4$.""",
    ["Bande passante"])

c.q("c5", r"""Adaptation **multi-section** : avec $w=e^{-j2\beta\ell}$, $\Gamma(w)\simeq\sum_{n=0}^N\Gamma_nw^n$. Quelles affirmations sont vraies ?""",
    [r"$N$ sections permettent de placer $N$ zéros de $\Gamma(w)$ dans la bande, ce qui l'élargit",
     r"Une seule section donne un zéro en $w=-1$ (c'est-à-dire $2\beta\ell=\pi$)",
     r"Le transformateur binomial à 2 sections a des coefficients d'interface proportionnels à $1,2,1$",
     r"Avec assez de sections, on obtient $\Gamma=0$ sur une bande infinie",
     r"Plus de sections raccourcit la longueur totale du transformateur"],
    [0, 1, 2], r"""$\Gamma(w)$ est un polynôme de degré $N$ en $w$ : il a $N$ racines que l'on place à volonté (sur le cercle $|w|=1$) en choisissant les impédances des sections.
- Binomial : $\Gamma(w)=\Gamma_0(1+w)^N$, zéro d'ordre $N$ en $w=-1$ : réponse très plate autour de $f_c$ ; pour $N=2$ les coefficients sont $\Gamma_0\{1,2,1\}$ ;
- Tchebychev : zéros répartis, ondulation contrôlée, bande plus large.
La bande reste **finie** (Bode–Fano) et la longueur totale **augmente** ($N\times\lambda_g/4$).""",
    ["Multi-section"], multiple=True)

c.q("c6", r"""Que dit la limite de **Bode–Fano** pour une charge RC (pulsation caractéristique $\omega_m$) adaptée par un réseau sans pertes ?""",
    [r"$-\displaystyle\int_0^\infty\ln|\Gamma(\omega)|\,\mathrm d\omega<\pi\omega_m$ : on ne peut pas élargir la bande sans dégrader le niveau d'adaptation",
     r"On peut obtenir $\Gamma=0$ sur toute bande en ajoutant assez de sections",
     r"La bande passante est infinie si l'adaptateur est sans pertes",
     r"Elle ne s'applique qu'aux transformateurs à une section"],
    0, r"""$-\ln|\Gamma|$ mesure la « qualité » de l'adaptation ($+\infty$ pour $\Gamma=0$). Son intégrale est **bornée** : c'est un budget fixe à répartir sur les fréquences.
Si l'on vise $|\Gamma|\le\Gamma_m$ sur $\Delta\omega$ et $|\Gamma|=1$ ailleurs (cas optimal) : $\Delta\omega\ln\frac1{\Gamma_m}<\pi\omega_m$, soit $\Gamma_m>\exp(-\pi\omega_m/\Delta\omega)$.
Cette limite s'applique **quel que soit** le nombre de sections ou la topologie : c'est une conséquence de la causalité et de la passivité. Un $\Gamma=0$ exact ne s'obtient qu'en des points isolés.""",
    ["Bode–Fano"])

c.q("c7", r"""On place un **stub en parallèle** sur une charge pour annuler sa partie réactive (schéma). Pourquoi raisonne-t-on en **admittances** ?""",
    [r"Car des éléments en parallèle ont des admittances qui s'additionnent : $y=y_a+y_s$",
     r"Car le stub est en série avec la charge",
     r"Car les admittances sont toujours réelles",
     r"C'est indifférent : impédances et admittances s'additionnent de la même façon en parallèle"],
    0, r"""En parallèle, la tension est commune et les **courants** s'ajoutent : $Y=Y_a+Y_s$. Le stub étant sans pertes, son admittance est imaginaire pure $y_s=jb_s$ : on choisit $b_s=-\Im(y_a)$ pour que $y$ devienne réelle.
Additionner les impédances serait juste pour un stub **en série** (rare en microstrip, car il faudrait couper la piste). Sur l'abaque, on passe de $z$ à $y$ par une symétrie par rapport au centre.""",
    ["Stub", "Admittance"], figure=FIG_STUB, page=6)

c.q("c8", r"""Il faut réaliser, avec un stub d'impédance $Z_c$, une admittance $y_s=-jb$ avec $b>0$, c'est-à-dire une impédance $z_s=+j/b$ (inductive). Quel stub est le plus **court** ?""",
    [r"Un stub en court-circuit, de longueur $s<\lambda_g/4$ telle que $\tan\beta s=1/b$",
     r"Un stub en circuit ouvert, de longueur $s<\lambda_g/4$",
     r"Les deux ont la même longueur",
     r"Aucun stub ne peut être inductif"],
    0, r"""Stub c.c. : $z=j\tan\beta s$, inductif pour $0<\beta s<\pi/2$, donc court. On impose $\tan\beta s=1/b$.
Stub c.o. : $z=-j/\tan\beta s$, capacitif quand il est court ; pour être inductif il faut $\lambda_g/4<s<\lambda_g/2$. Il est exactement **$\lambda_g/4$ plus long** que le stub c.c. équivalent (un c.o. est un c.c. décalé d'un quart d'onde).
En pratique on choisit aussi selon la technologie : le c.o. évite un via vers la masse en microstrip.""",
    ["Stub"], page=6)

c.q("c9", r"""Adaptation **single-stub** (schéma : une ligne de longueur $\ell$ puis un stub $s$ en parallèle). Quel est le principe ?""",
    [r"Choisir $\ell$ pour que l'admittance ramenée ait une partie réelle égale à 1 ($y'=1+jb$), puis annuler $jb$ avec le stub",
     r"Choisir $\ell=\lambda_g/4$ et $s=\lambda_g/4$ dans tous les cas",
     r"Choisir $\ell$ pour rendre l'impédance réelle, puis utiliser le stub comme transformateur",
     r"Le stub doit être placé directement sur la charge"],
    0, r"""Sur l'abaque, déplacer le point le long de la ligne revient à tourner autour du centre (sens horaire) : on tourne jusqu'à rencontrer le cercle $g=1$. Là, $y'=1+jb$.
Le stub en parallèle apporte $-jb$ : $y=1$, adapté. Sans abaque : avec $t=\tan\beta\ell$ et $z_a=r_a+jx_a$, la condition $\Re(y_a')=1$ s'écrit $t^2(1-r_a)+2x_at+|z_a|^2-r_a=0$ (deux solutions par demi-longueur d'onde).
Intérêt : un seul type de ligne ($Z_c$), pas de transformateur à haute impédance difficile à graver.""",
    ["Single-stub", "Abaque de Smith"], figure=FIG_SINGLE, page=6)

c.q("c10", r"""On réalise en microstrip un stub de 50 Ω et un transformateur de 120 Ω sur le même substrat, à la même fréquence. Quelle affirmation est vraie ?""",
    [r"Les deux lignes n'ont pas la même largeur, donc pas la même $\varepsilon_e$ ni la même $\lambda_g$ : il faut calculer $\lambda_g$ pour chacune",
     r"Elles ont la même $\lambda_g$ car le substrat est le même",
     r"La ligne de 120 Ω est la plus large",
     r"$\lambda_g$ ne dépend que de la fréquence"],
    0, r"""En microstrip, $Z_c$ se règle par $w/h$ : forte impédance $\Rightarrow$ piste **étroite** (moins de capacité linéique). Une piste étroite a plus de champ dans l'air : $\varepsilon_e$ plus faible, $\lambda_g=\lambda_0/\sqrt{\varepsilon_e}$ plus grande.
Il faut donc lire $\varepsilon_e$ sur les abaques pour **chaque** largeur. Utiliser une $\lambda_g$ unique décale la fréquence d'adaptation.""",
    ["Microstrip", "Permittivité effective"], page=6)

c.q("c11", r"""Un adaptateur est conçu pour une charge **très** désadaptée ($|\Gamma_1\Gamma_2|$ proche de 1). Qu'observe-t-on dans le domaine temporel lorsqu'on envoie une impulsion courte ?""",
    [r"Une longue suite d'échos qui décroissent lentement : la réponse est résonante, peu amortie",
     r"Une seule réflexion immédiate",
     r"Aucune réflexion, car l'adaptation est parfaite à $f_c$",
     r"Une réponse plus courte qu'avec une charge peu désadaptée"],
    0, r"""Le dénominateur donne des échos d'amplitude $(-\Gamma_1\Gamma_2)^n$, retardés de $n$ allers-retours. Si $|\Gamma_1\Gamma_2|\to1$, ils décroissent très lentement : l'énergie reste piégée dans la section (cavité de facteur de qualité élevé).
Le régime permanent adapté n'est atteint qu'après de nombreux allers-retours : c'est l'équivalent temporel de la bande étroite (temps de réponse $\propto$ 1/bande). Une impulsion courte, large bande, est donc mal transmise.""",
    ["Analyse temporelle", "Bande passante"])

e = F.chapitre("exos", "3.1 Exercices")

e.num("e1", r"""Calculer l'impédance du transformateur quart d'onde qui adapte une charge $R_L=100\ \Omega$ à une ligne $Z_0=50\ \Omega$.""",
      70.7, r"""$$Z_c'=\sqrt{Z_0R_L}=\sqrt{50\times100}=\sqrt{5000}\simeq70{,}7\ \Omega.$$
Vérification : $Z_i=\frac{70{,}7^2}{100}=50\ \Omega$. La moyenne arithmétique (75 Ω) donnerait $Z_i=56{,}25\ \Omega$, non adapté.""",
      unite="Ω", tol_rel=0.01, notions=["Transformateur λ/4"])

e.num("e2", r"""Un transformateur quart d'onde de 70,7 Ω est réalisé en microstrip pour $f_c=3$ GHz ; sa piste a une permittivité effective $\varepsilon_e=2{,}9$. Quelle est sa longueur physique, en mm ?""",
      14.7, r"""$$\lambda_0=\frac{c}{f}=100\ \text{mm},\quad\lambda_g=\frac{100}{\sqrt{2{,}9}}=58{,}7\ \text{mm},\quad\ell=\frac{\lambda_g}{4}\simeq14{,}7\ \text{mm}.$$
Erreurs fréquentes : oublier $\sqrt{\varepsilon_e}$ (25 mm) ou prendre $\lambda_g/2$.""",
      unite="mm", tol_rel=0.02, notions=["Transformateur λ/4", "Longueur d'onde guidée"])

e.num("e3", r"""Transformateur $\lambda_g/4$ adaptant $R_L=200\ \Omega$ à $Z_0=50\ \Omega$. On tolère $|\Gamma|\le\Gamma_m=0{,}1$. Avec l'approximation $|\Gamma|\simeq\pi|\Gamma_1|\dfrac{\Delta\omega}{\omega_c}$, quel écart relatif $\Delta\omega/\omega_c$ autour de $f_c$ reste dans la tolérance ? Réponse en %.""",
      9.5, r"""$Z_c'=\sqrt{50\times200}=100\ \Omega$, $\Gamma_1=\frac{100-50}{100+50}=\frac13$.
$$\frac{\Delta\omega}{\omega_c}\simeq\frac{\Gamma_m}{\pi|\Gamma_1|}=\frac{0{,}1}{\pi/3}\simeq0{,}095=9{,}5\,\%.$$
La bande utile s'étend donc d'environ $\pm9{,}5\,\%$ autour de $f_c$. Avec $R_L=100\ \Omega$ ($\Gamma_1=0{,}17$), on obtiendrait environ le double.""",
      unite="%", tol_rel=0.05, notions=["Bande passante"])

e.q("e4", r"""Avec un transformateur $\lambda_g/4$ sur une ligne 50 Ω, quelle charge réelle pourra être adaptée sur la **bande la plus large** ?""",
    [r"$R_L=100\ \Omega$", r"$R_L=400\ \Omega$", r"$R_L=10\ \Omega$", r"Toutes sur la même bande"],
    0, r"""La bande est inversement proportionnelle à $|\Gamma_1|=\left|\frac{\sqrt{R_L}-\sqrt{Z_0}}{\sqrt{R_L}+\sqrt{Z_0}}\right|$ :
- 100 Ω : $\frac{10-7{,}07}{17{,}07}=0{,}17$ ;
- 400 Ω : $\frac{20-7{,}07}{27{,}07}=0{,}48$ ;
- 10 Ω : $\frac{|3{,}16-7{,}07|}{10{,}23}=0{,}38$.
La charge la plus proche de 50 Ω (au sens du **rapport** $R_L/Z_0$, ici 2 contre 8 et 5) est la plus facile à adapter largement.""",
    ["Bande passante"])

e.num("e5", r"""Transformateur $\lambda_g/4$ avec $\Gamma_1=\Gamma_2=1/3$ (petites réflexions : $|\Gamma|\simeq2|\Gamma_1|\,|\cos\frac{\pi f}{2f_c}|$). Que vaut $|\Gamma|$ à $f=1{,}5f_c$ ?""",
      0.471, r"""$$|\Gamma|\simeq2\times\frac13\times\Big|\cos\frac{3\pi}{4}\Big|=\frac23\times0{,}707\simeq0{,}47.$$
À $f=1{,}5f_c$ le tronçon fait $3\lambda_g/8$ : l'aller-retour vaut $3\pi/2$ au lieu de $\pi$, les deux réflexions ne sont plus en opposition. À $f=2f_c$ ($\lambda_g/2$, transparent) on retrouverait $|\Gamma|=2/3$, presque la désadaptation de départ ($0{,}6$ exactement, avec le dénominateur). La réponse est périodique : adaptation aussi à $3f_c$, $5f_c$…""",
      tol=0.01, notions=["Bande passante"])

e.num("e6", r"""Transformateur **binomial à 2 sections** entre $Z_0=50\ \Omega$ et $Z_L=100\ \Omega$ : $\Gamma(w)=\Gamma_0(1+w)^2$ avec $\Gamma_0=\frac14\dfrac{Z_L-Z_0}{Z_L+Z_0}$. Quel est le coefficient de réflexion de l'interface **du milieu** ?""",
      0.1667, r"""$\Gamma(w)=\Gamma_0+2\Gamma_0w+\Gamma_0w^2$ : les trois interfaces ont pour coefficients $\Gamma_0$, $2\Gamma_0$, $\Gamma_0$.
$$\Gamma_0=\frac14\cdot\frac{50}{150}=\frac1{12}\simeq0{,}083,\qquad 2\Gamma_0=\frac16\simeq0{,}167.$$
Le facteur $\frac14$ vient de la limite $\omega\to0$ ($w=1$) : $\Gamma(1)=4\Gamma_0$ doit valoir la réflexion directe $\frac{Z_L-Z_0}{Z_L+Z_0}$ (les sections sont alors de longueur nulle). Les impédances des sections s'en déduisent de proche en proche ($\approx59$ Ω puis $\approx84$ Ω).""",
      tol=0.003, notions=["Multi-section"])

e.q("e7", r"""Le graphe montre $|\Gamma(f)|$ pour deux adaptateurs de la même charge : (a) une section $\lambda_g/4$, (b) un binomial à 2 sections. Quelles affirmations sont vraies ?""",
    [r"(b) est la courbe en tirets : zéro double en $f_c$, donc plus plate et plus large bande à $|\Gamma|\le0{,}1$",
     r"(a) est la courbe pleine, en $|\cos(\pi f/2f_c)|$",
     r"Les deux s'annulent aussi en $f=3f_c$",
     r"(b) est la plus large bande car elle est la plus courte",
     r"(a) a la meilleure adaptation à $f=f_c/2$"],
    [0, 1, 2], r"""- Une section : $|\Gamma|\propto|1+w|=2|\cos\frac{\pi f}{2f_c}|$, zéro simple (la courbe pleine coupe l'axe en pente).
- Binomial 2 sections : $|\Gamma|\propto|1+w|^2=4\cos^2\frac{\pi f}{2f_c}$, zéro **double** : la courbe en tirets est tangente à l'axe, elle reste sous 0,1 sur une plage plus large.
- Les deux réponses sont périodiques ($w$ dépend de $f$ par $e^{-j\pi f/f_c}$) : zéros aussi en $3f_c$, $5f_c$…
- (b) est **plus longue** ($2\times\lambda_g/4$) ; à $f_c/2$, le binomial est meilleur ($\cos^2$ plus petit que $\cos$, C faux).""",
    ["Multi-section", "Bande passante"], figure=FIG_BANDE, multiple=True, melanger=False)

e.num("e8", r"""Bode–Fano : une charge RC a une pulsation caractéristique $\omega_m$. On veut l'adapter sur une bande $\Delta\omega=2\omega_m$. Quel est le **meilleur** $\Gamma_m$ (module, constant dans la bande) que l'on puisse espérer ?""",
      0.208, r"""$$\Gamma_m>\exp\Big(-\frac{\pi\omega_m}{\Delta\omega}\Big)=\exp\Big(-\frac\pi2\Big)\simeq0{,}208,$$
soit $20\log_{10}0{,}208\simeq-13{,}6$ dB ($=-27{,}3\times0{,}5$). Doubler encore la bande ($\Delta\omega=4\omega_m$) donnerait $e^{-\pi/4}=0{,}46$ : on paie la largeur de bande en qualité d'adaptation, quel que soit le circuit.""",
      tol=0.005, notions=["Bode–Fano"])

e.num("e9", r"""On adapte une antenne $Z_a=20+40j\ \Omega$ à une ligne $Z_c=50\ \Omega$ par un stub en parallèle sur l'antenne, puis un transformateur $\lambda_g/4$ (schéma). Quelle doit être l'impédance $Z_c'$ du transformateur ?""",
      70.7, r"""1. $z_a=0{,}4+0{,}8j$, $|z_a|^2=0{,}8$, $y_a=\frac{\bar z_a}{|z_a|^2}=\frac{0{,}4-0{,}8j}{0{,}8}=0{,}5-j$.
2. Le stub annule $-j$ : $y_s=+j$, il reste $y_L=0{,}5$, soit $Z_L=Z_c/0{,}5=100\ \Omega$.
3. $Z_c'=\sqrt{Z_cZ_L}=\sqrt{50\times100}\simeq70{,}7\ \Omega$.
Piège : appliquer $\sqrt{50\times|Z_a|}$ ou utiliser la partie réelle de $Z_a$ ($\sqrt{50\times20}=31{,}6$ Ω) : la partie réelle de l'**admittance** n'est pas l'inverse de la partie réelle de l'impédance.""",
      unite="Ω", tol_rel=0.01, notions=["Stub", "Transformateur λ/4", "Admittance"], figure=FIG_STUB, page=6)

e.q("e10", r"""On adapte une antenne $Z_a=20+40j\ \Omega$ à une ligne $Z_c=50\ \Omega$ par un stub en parallèle sur l'antenne (puis un transformateur $\lambda_g/4$). Le stub doit apporter l'admittance réduite $y_s=+j$. Quel stub de 50 Ω choisir, le plus court possible ?""",
    [r"Circuit ouvert, $s=\lambda_g/8$", r"Court-circuit, $s=\lambda_g/8$", r"Circuit ouvert, $s=3\lambda_g/8$", r"Court-circuit, $s=\lambda_g/4$"],
    0, r"""$y_s=+j$ signifie une susceptance positive, donc **capacitive** : $z_s=1/y_s=-j$.
- Stub c.o. : $z=-j/\tan\beta s=-j\Rightarrow\tan\beta s=1$, $\beta s=\pi/4$, $s=\lambda_g/8$ ;
- stub c.c. : $z=j\tan\beta s=-j\Rightarrow\tan\beta s=-1$, $\beta s=3\pi/4$, $s=3\lambda_g/8$ (plus long d'un quart d'onde).
Le c.o. court est capacitif, le c.c. court est inductif : ici le c.o. gagne.""",
    ["Stub"], page=6)

e.num("e11", r"""Adaptation single-stub d'une charge **réelle** $Z_a=100\ \Omega$ sur une ligne $50\ \Omega$ (schéma). Quelle est la plus petite longueur $\ell$ (en fraction de $\lambda_g$) pour laquelle $\Re(y')=1$ ?""",
      0.152, r"""$z_a=2$ ($r_a=2$, $x_a=0$). L'équation $t^2(1-r_a)+2x_at+|z_a|^2-r_a=0$ devient $-t^2+2=0$, d'où $t=\tan\beta\ell=\sqrt2$ (on garde la racine positive pour la plus petite longueur).
$$\beta\ell=\arctan\sqrt2=0{,}955\ \text{rad},\qquad\frac{\ell}{\lambda_g}=\frac{0{,}955}{2\pi}\simeq0{,}152.$$
Vérification : $z'=\frac{2+j\sqrt2}{1+2j\sqrt2}=0{,}667-0{,}471j$ et $y'=1/z'=1+0{,}707j$ : partie réelle 1. Le stub c.c. doit alors apporter $-0{,}707j$ : $\tan\beta s=1/0{,}707$, $s\simeq0{,}152\lambda_g$ aussi.""",
      unite="λg", tol=0.003, notions=["Single-stub"], figure=FIG_SINGLE, page=6)

e.q("e12", r"""Deux transformateurs $\lambda_g/4$ sur une ligne 50 Ω : l'un adapte 200 Ω ($\Gamma_1=\Gamma_2=1/3$), l'autre 5000 Ω ($\Gamma_1=\Gamma_2\simeq0{,}82$). Que dire de leurs réponses à une impulsion ?""",
    [r"Les échos sont multipliés par $-\Gamma_1\Gamma_2$ à chaque aller-retour : $-0{,}11$ pour 200 Ω, $-0{,}67$ pour 5000 Ω, dont la réponse dure bien plus longtemps",
     r"Les deux réponses ont la même durée car la longueur est la même",
     r"Le transformateur de 5000 Ω répond plus vite car il est plus désadapté",
     r"Aucun écho n'existe car l'adaptation est parfaite à $f_c$"],
    0, r"""Après chaque aller-retour, l'onde piégée est multipliée par $-\Gamma_1\Gamma_2$ :
- 200 Ω : $|\Gamma_1\Gamma_2|=1/9$ ; au bout de 3 allers-retours, l'écho est à $1/729$ : réponse quasi instantanée ;
- 5000 Ω : $0{,}67$ ; il faut environ 12 allers-retours pour descendre sous 1 % ($0{,}67^{12}\approx0{,}008$).
Cohérent avec la bande : forte désadaptation $\Rightarrow$ bande étroite $\Rightarrow$ réponse longue. L'adaptation parfaite à $f_c$ concerne le **régime permanent** sinusoïdal, pas le transitoire.""",
    ["Analyse temporelle"])

e.num("e13", r"""Une antenne présente $Z_a=10-50j\ \Omega$ sur une ligne de $50\ \Omega$. On l'adapte par stub parallèle + transformateur $\lambda_g/4$. Calculer l'impédance du transformateur (en Ω).""",
      114, r"""$z_a=0{,}2-j$, $|z_a|^2=1{,}04$, $y_a=\frac{\bar z_a}{|z_a|^2}=\frac{0{,}2+j}{1{,}04}=0{,}192+0{,}962j$.
Le stub annule $0{,}962j$ (il doit apporter $-0{,}962j$, inductif : stub c.c. court) ; il reste $y_L=0{,}192$, soit $Z_L=50/0{,}192\simeq260\ \Omega$.
$$Z_c'=\sqrt{50\times260}\simeq114\ \Omega.$$
Plus la partie réelle de l'antenne est faible devant sa réactance, plus $Z_L$ est grande et plus le transformateur doit avoir une impédance élevée (piste microstrip très fine, difficile à graver). C'est une motivation pour le **single-stub**, qui n'utilise que des lignes de 50 Ω.""",
      unite="Ω", tol_rel=0.02, notions=["Stub", "Transformateur λ/4", "Admittance"], page=6)
