from commun import Fichier

F = Fichier("HF_H5_Guides_ondes", "h5", "H5 — Guides d'ondes", page=11)

FIG_ZIGZAG = r"""
\begin{tikzpicture}
\draw[line width=1.4pt] (0,0) -- (7,0); \draw[line width=1.4pt] (0,1.6) -- (7,1.6);
\foreach \x in {0,1.6,3.2,4.8} {\draw[->] (\x,0) -- (\x+0.8,1.6); \draw[->] (\x+0.8,1.6) -- (\x+1.6,0);}
\draw[cote] (-0.3,0) -- node[left]{$h$} (-0.3,1.6);
\draw (0.25,0) arc (0:63:0.25); \node[font=\footnotesize] at (0.55,0.25) {$\alpha_m$};
\draw[->] (7.2,0.8) -- (8.2,0.8) node[right]{$z$};
\end{tikzpicture}
"""

FIG_DISPERSION = r"""
\begin{tikzpicture}[xscale=1.3,yscale=1.1]
\draw[->] (0,0) -- (5.3,0) node[below]{$f$ (GHz)};
\draw[->] (0,0) -- (0,4.3) node[left]{$\beta$};
\draw[thick] (0,0) -- (4.3,4.0) node[above]{(a)};
\draw[thick, domain=1.5:5, samples=80] plot (\x, {0.93*sqrt(\x*\x-2.25)});
\draw[thick, domain=3:5, samples=80] plot (\x, {0.93*sqrt(\x*\x-9)});
\node[right] at (5,4.44) {(b)};
\node[right] at (5,3.72) {(c)};
\foreach \f/\t in {1.5/15, 3/30, 4.5/45} \draw (\f,0) -- (\f,-0.08) node[below]{\t};
\draw[densely dotted] (4,0) node[below=10pt]{40} -- (4,4.1);
\end{tikzpicture}
"""

FIG_SIW = r"""
\begin{tikzpicture}
\fill[black!8] (0,0) rectangle (7,2.4);
\foreach \x in {0.3,0.9,...,6.9} {\fill[black] (\x,2.1) circle (0.15); \fill[black] (\x,0.3) circle (0.15);}
\draw[cote] (7.3,0.3) -- node[right]{$w$} (7.3,2.1);
\draw[cote] (0.3,2.55) -- node[above]{$s$} (0.9,2.55);
\draw[->] (1.55,1.5) -- (1.55,2.0); \draw[->] (1.55,2.8) -- (1.55,2.27);
\node[right,font=\footnotesize] at (1.6,1.45) {$d$};
\draw[->] (2.5,1.2) -- (5,1.2) node[right]{propagation};
\end{tikzpicture}
"""

FIG_IRIS = r"""
\begin{tikzpicture}
\draw[line width=1.4pt] (0,0) -- (7,0); \draw[line width=1.4pt] (0,1.8) -- (7,1.8);
\fill (3.4,0) rectangle (3.6,0.6); \fill (3.4,1.8) rectangle (3.6,1.2);
\draw[->] (0.4,0.9) -- (2.4,0.9) node[midway,above]{mode fondamental};
\draw[densely dashed] (3.5,-0.3) -- (3.5,2.1) node[above]{iris};
\foreach \r in {0.35,0.6,0.85} {\draw[black!50] (3.5,0.9) ++(-\r,0) arc (180:150:\r); \draw[black!50] (3.5,0.9) ++(\r,0) arc (0:30:\r);}
\node[font=\footnotesize,align=center] at (5.6,0.5) {modes évanescents\\(localisés)};
\end{tikzpicture}
"""

c = F.chapitre("cours", "5.0 Questions de cours")

c.q("c1", r"""Guide à plaques parallèles (schéma) : l'onde se propage par réflexions successives sous l'angle $\alpha_m$. Quelle condition définit les modes ?""",
    [r"$2h\sin\alpha_m=m\lambda$ : après un aller-retour entre les plaques, l'onde doit se retrouver en phase avec elle-même",
     r"$h\cos\alpha_m=m\lambda$",
     r"$2h=m\lambda$ quel que soit l'angle",
     r"Tous les angles sont permis"],
    0, r"""Une onde plane qui rebondit entre les plaques interfère avec elle-même : seules les directions pour lesquelles la différence de marche transverse (aller-retour, $2h\sin\alpha_m$) vaut un nombre entier de longueurs d'onde donnent une interférence constructive durable. Ce sont les **modes**.
On en déduit $\sin\alpha_m=\frac{m\lambda}{2h}=\frac{f_{c,m}}{f}$, ce qui n'a de solution que si $f\ge f_{c,m}=\frac{mv}{2h}$.""",
    ["Modes guidés", "Fréquence de coupure"], figure=FIG_ZIGZAG)

c.q("c2", r"""Que se passe-t-il pour un mode d'un guide à une fréquence **inférieure** à sa fréquence de coupure ?""",
    [r"$k_z$ devient imaginaire : le champ décroît exponentiellement ($e^{-\alpha z}$) sans transporter de puissance active ; le mode est évanescent",
     r"Le mode se propage plus vite que la lumière",
     r"Le mode se propage avec de fortes pertes ohmiques",
     r"Le champ du mode est rigoureusement nul partout"],
    0, r"""$k_z=\sqrt{k^2-k_c^2}$ : pour $f<f_c$, $k<k_c$ et $k_z=-j\alpha$ avec $\alpha=\sqrt{k_c^2-k^2}$. Le champ $e^{-jk_zz}=e^{-\alpha z}$ décroît sans osciller.
Cette atténuation n'est **pas** due à des pertes : c'est une onde réactive (comme une ligne chargée par une réactance pure), qui ne transporte pas de puissance moyenne. Le mode n'est pas nul : il existe près des sources et des discontinuités, sur une distance de l'ordre de $1/\alpha$.""",
    ["Mode évanescent", "Fréquence de coupure"])

c.q("c3", r"""Quelles affirmations sur la classification des modes sont vraies ?""",
    [r"Un mode TEM a $E_z=H_z=0$ et une fréquence de coupure nulle",
     r"Un mode TEM nécessite au moins deux conducteurs",
     r"Un mode TE a $E_z=0$ et $H_z\neq0$",
     r"Un guide rectangulaire creux possède un mode TEM",
     r"La microstrip propage un mode TEM pur"],
    [0, 1, 2], r"""- TEM : champs entièrement transverses, $f_c=0$ ; il faut deux conducteurs pour porter une tension statique entre eux (coaxial, bifilaire, plaques parallèles).
- TE (transverse électrique) : $E_z=0$, $H_z\neq0$ ; TM : $H_z=0$, $E_z\neq0$. Ils ont $f_c>0$.
- Un guide creux n'a qu'**un** conducteur : pas de TEM, son mode fondamental (TE$_{10}$ en rectangulaire) a une coupure.
- La microstrip mélange deux milieux (air et substrat) : son mode est **quasi-TEM** (petites composantes longitudinales), pas TEM pur.""",
    ["Classification des modes"], multiple=True)

c.q("c4", r"""Pour un mode TE ou TM au-dessus de sa coupure, dans un guide rempli d'un milieu de vitesse $v$, quelles relations sont vraies ?""",
    [r"$v_\varphi=\dfrac{v}{\sqrt{1-(f_c/f)^2}}>v$", r"$v_g=v\sqrt{1-(f_c/f)^2}<v$", r"$v_\varphi v_g=v^2$",
     r"$v_\varphi>c$ viole la relativité", r"$v_g$ tend vers $v$ quand $f$ tend vers $f_c$"],
    [0, 1, 2], r"""$k_z=k\sqrt{1-(f_c/f)^2}<k$, donc $v_\varphi=\omega/k_z>v$.
$v_g=\mathrm d\omega/\mathrm dk_z=v\sqrt{1-(f_c/f)^2}$ : c'est la vitesse de l'**énergie**, elle reste inférieure à $v$. Le produit vaut $v^2$.
Image du zigzag : l'onde avance à $v$ le long de son trajet en biais, l'énergie progresse en $z$ à $v\cos\alpha_m$ ; les fronts d'onde coupent l'axe à $v/\cos\alpha_m$ (comme le point de contact d'une vague oblique sur une digue). Près de la coupure, $\alpha_m\to90°$ : l'onde rebondit presque perpendiculairement, $v_g\to0$ (E faux).""",
    ["Vitesses de phase et de groupe"], multiple=True)

c.q("c5", r"""Pourquoi la propagation dans un guide (modes TE/TM) est-elle **dispersive** ?""",
    [r"Car $k_z=\sqrt{k^2-k_c^2}$ n'est pas proportionnel à $\omega$ : chaque fréquence a sa propre vitesse de phase et de groupe",
     r"Car les parois du guide sont résistives",
     r"Car le guide est rempli d'air",
     r"Elle ne l'est pas : seul le TEM est dispersif"],
    0, r"""Dispersion : $v_\varphi$ (et $v_g$) dépend de la fréquence. Ici $v_g=v\sqrt{1-(f_c/f)^2}$ varie fortement près de la coupure : une impulsion large bande s'étale, les composantes basses arrivant en retard.
Le TEM, avec $k=\omega/v$ linéaire, n'est pas dispersif (dans un milieu non dispersif). La dispersion du guide est **géométrique** : elle existe même avec des parois parfaites et du vide. On travaille donc souvent assez loin au-dessus de $f_c$ (typiquement $1{,}25f_c$ à $1{,}9f_c$ en rectangulaire).""",
    ["Dispersion", "Vitesses de phase et de groupe"])

c.q("c6", r"""Que dit le formalisme de **Marcuvitz–Schwinger** ?""",
    [r"Chaque mode d'un guide se modélise comme une ligne de transmission équivalente, avec sa constante $k_{z,i}$ et son impédance modale $Z_i$",
     r"Un guide d'ondes ne peut pas se ramener à des lignes",
     r"Tous les modes d'un guide ont la même impédance",
     r"Seul le TEM peut être modélisé par une ligne"],
    0, r"""Les champs transverses de chaque mode jouent le rôle de $V$ et $I$ ; ils vérifient des équations des télégraphistes avec $k_{z,i}$ et une impédance d'onde $Z_i$ (différente pour TE et TM, et dépendante de la fréquence).
Intérêt : on réutilise **tous** les outils des lignes (impédance ramenée, $\Gamma$, abaque de Smith, adaptation, matrice S) dans les guides. Un mode évanescent devient une ligne à $k_z$ imaginaire, d'impédance réactive.""",
    ["Marcuvitz–Schwinger"])

c.q("c7", r"""Un iris (obstacle métallique fin, schéma) est placé dans un guide monomode. Comment le modélise-t-on et pourquoi ?""",
    [r"Par une réactance en parallèle sur la ligne équivalente : les modes évanescents excités localement stockent de l'énergie réactive",
     r"Par une résistance série : l'iris dissipe de la puissance",
     r"Il n'a aucun effet si le guide est monomode",
     r"Par une ligne $\lambda_g/4$"],
    0, r"""Le seul mode fondamental ne peut pas satisfaire les nouvelles conditions aux limites imposées par l'obstacle : il faut ajouter des modes d'ordre supérieur. Ceux-ci sont **évanescents** (guide monomode) : ils restent confinés près de l'iris et stockent de l'énergie électrique ou magnétique, sans emporter de puissance.
Vu du mode fondamental, l'effet est celui d'une **réactance localisée** (capacitive ou inductive selon la forme de l'iris), qui crée une réflexion. Ces éléments servent à construire des filtres et des adaptateurs en guide.""",
    ["Discontinuités", "Mode évanescent"], figure=FIG_IRIS)

c.q("c8", r"""Qu'appelle-t-on la plage **monomode** d'un guide, et pourquoi la recherche-t-on ?""",
    [r"La bande entre la coupure du mode fondamental et celle du mode suivant : un seul mode se propage, donc pas d'interférences entre modes de vitesses différentes",
     r"La bande où aucun mode ne se propage",
     r"La bande au-dessus de toutes les coupures",
     r"La bande où le TEM est le seul à être évanescent"],
    0, r"""Si plusieurs modes se propagent, l'énergie se répartit entre eux selon l'excitation, chacun avec sa vitesse : la transmission devient imprévisible (dispersion intermodale, réflexions sur les discontinuités vers d'autres modes).
En monomode, toute discontinuité ne fait que réfléchir le mode fondamental et exciter des modes évanescents locaux : la modélisation par **une** ligne équivalente est exacte. Pour un guide rectangulaire $a=2b$, la plage va de $f_{c,10}$ à $2f_{c,10}$.""",
    ["Classification des modes", "Fréquence de coupure"])

c.q("c9", r"""Une ligne microstrip attaque un guide intégré au substrat (SIW). De quoi dépend l'efficacité de la transition ?""",
    [r"Du recouvrement modal $\int_A\mathbf e_{MS}\cdot\mathbf e_{SIW}\,\mathrm dS$ : il faut que le champ de la microstrip ressemble à celui du mode fondamental du SIW",
     r"Uniquement de l'égalité des impédances caractéristiques",
     r"De la longueur de la microstrip",
     r"De rien : toute transition transmet 100 % de la puissance"],
    0, r"""Une onde arrivant sur une transition se décompose sur les modes du nouveau guide ; la part transmise dans le mode fondamental est proportionnelle à l'**intégrale de recouvrement** des champs normalisés.
Si la microstrip est désaxée, son champ ressemble davantage à un mode d'ordre supérieur (antisymétrique) : il est excité au détriment du fondamental (et réfléchi s'il est évanescent). D'où les transitions en « taper » (évasement progressif) qui transforment doucement un champ en l'autre.""",
    ["Discontinuités"])

e = F.chapitre("exos", "5.1 Exercices")

e.num("e1", r"""Guide à plaques parallèles rempli d'air, d'écartement $h=5$ mm. Quelle est la fréquence de coupure du premier mode TE/TM ($m=1$), $f_{c,1}=\dfrac{mv}{2h}$ ?""",
      30, r"""$$f_{c,1}=\frac{c}{2h}=\frac{3\cdot10^8}{2\times5\cdot10^{-3}}=3\cdot10^{10}\ \text{Hz}=30\ \text{GHz}.$$
À cette fréquence, $h=\lambda/2$ : une demi-longueur d'onde « tient » entre les plaques. Le mode TEM ($m=0$) existe aussi dans ce guide (deux conducteurs) et se propage à toute fréquence.""",
      unite="GHz", tol_rel=0.01, notions=["Fréquence de coupure"])

e.num("e2", r"""Guide à plaques parallèles d'écartement $h=1$ cm, rempli d'un diélectrique $\varepsilon_r=4$. Quelle est la fréquence de coupure du mode $m=1$ ?""",
      7.5, r"""$v=c/\sqrt{\varepsilon_r}=1{,}5\cdot10^8$ m/s, donc
$$f_{c,1}=\frac{v}{2h}=\frac{1{,}5\cdot10^8}{0{,}02}=7{,}5\ \text{GHz}.$$
Le diélectrique divise la coupure par $\sqrt{\varepsilon_r}$ : utile pour miniaturiser un guide (c'est le principe du SIW), au prix de pertes diélectriques.""",
      unite="GHz", tol_rel=0.01, notions=["Fréquence de coupure"])

e.num("e3", r"""Un mode a une fréquence de coupure $f_c$. On travaille à $f=2f_c$. Que vaut le rapport $\beta/k$ (constante de propagation guidée sur nombre d'onde du milieu) ?""",
      0.866, r"""$$\frac{\beta}{k}=\sqrt{1-\Big(\frac{f_c}{f}\Big)^2}=\sqrt{1-\frac14}=\frac{\sqrt3}{2}\simeq0{,}866.$$
La longueur d'onde guidée vaut donc $\lambda_g=\lambda/0{,}866=1{,}155\lambda$ : elle est **plus grande** que dans le milieu libre.""",
      tol=0.005, notions=["Modes guidés"])

e.num("e4", r"""Guide rempli d'air, $f=1{,}25f_c$. Calculer la vitesse de groupe $v_g$, en $10^8$ m/s.""",
      1.8, r"""$$v_g=c\sqrt{1-\Big(\frac{f_c}{f}\Big)^2}=3\cdot10^8\sqrt{1-0{,}64}=3\cdot10^8\times0{,}6=1{,}8\cdot10^8\ \text{m/s}.$$
La vitesse de phase vaut $v_\varphi=c/0{,}6=5\cdot10^8$ m/s $>c$, et on vérifie $v_\varphi v_g=9\cdot10^{16}=c^2$.""",
      unite="×10⁸ m/s", tol_rel=0.01, notions=["Vitesses de phase et de groupe"])

e.num("e5", r"""Guide à plaques parallèles, air, $f_{c,1}=15$ GHz. À $f=20$ GHz, quelle est la longueur d'onde guidée $\lambda_g$ du mode 1, en mm ?""",
      22.7, r"""$\lambda=c/f=15$ mm et
$$\lambda_g=\frac{\lambda}{\sqrt{1-(f_c/f)^2}}=\frac{15}{\sqrt{1-0{,}5625}}=\frac{15}{0{,}661}\simeq22{,}7\ \text{mm}.$$
C'est cette longueur (et non $\lambda$) qu'il faut utiliser pour dimensionner un tronçon $\lambda_g/4$ dans le guide.""",
      unite="mm", tol_rel=0.01, notions=["Modes guidés"])

e.num("e6", r"""Guide à plaques parallèles (air) dont le mode 1 a pour coupure $f_{c,1}=15$ GHz, utilisé à $f=20$ GHz. Sous quel angle $\alpha_1$ (par rapport aux plaques, schéma) les ondes planes du mode 1 rebondissent-elles ? Réponse en degrés.""",
      48.6, r"""$\sin\alpha_1=\dfrac{\lambda}{2h}=\dfrac{f_{c,1}}{f}=0{,}75$, donc $\alpha_1=\arcsin0{,}75\simeq48{,}6°$.
Contrôle : $v_g=c\cos\alpha_1=3\cdot10^8\times0{,}661$, cohérent avec $\sqrt{1-0{,}75^2}$. Quand $f\to f_c$, $\alpha_1\to90°$ (l'onde rebondit sur place) ; quand $f\to\infty$, $\alpha_1\to0$ (l'onde file droit, comme un TEM).""",
      unite="°", tol_rel=0.01, notions=["Modes guidés", "Vitesses de phase et de groupe"], figure=FIG_ZIGZAG)

e.num("e7", r"""Guide à plaques parallèles, air, $h=1$ cm. À $f=40$ GHz, quel est le plus grand indice $m$ de mode TE/TM qui se propage ?""",
      2, r"""$f_{c,m}=m\frac{c}{2h}=m\times15$ GHz : $f_{c,1}=15$, $f_{c,2}=30$, $f_{c,3}=45$ GHz.
À 40 GHz, les modes $m=1$ et $m=2$ se propagent (en TE et en TM), $m=3$ est évanescent. En ajoutant le TEM, le guide est fortement **multimode** : il faudrait $h<3{,}75$ mm pour ne garder que le TEM à 40 GHz.""",
      tol=0, notions=["Fréquence de coupure", "Classification des modes"])

e.q("e8", r"""Diagramme de dispersion $\beta(f)$ d'un guide à plaques parallèles (air) : trois courbes (a), (b), (c). Quelles affirmations sont vraies ?""",
    [r"(a) est le mode TEM, non dispersif", r"(b) est le mode $m=1$, de coupure 15 GHz", r"À 40 GHz, trois modes (a), (b), (c) se propagent",
     r"(c) a la vitesse de groupe la plus grande à 40 GHz", r"Sous 15 GHz, aucun mode ne se propage"],
    [0, 1, 2], r"""- (a) est une droite passant par l'origine : $\beta=\omega/c$, TEM, $f_c=0$, non dispersif.
- (b) part de $f=15$ GHz, (c) de 30 GHz : modes $m=1$ et $m=2$. À 40 GHz (ligne pointillée), les trois existent.
- La vitesse de groupe est la pente $\mathrm d\omega/\mathrm d\beta$ : (c), plus proche de sa coupure, a la courbe la plus raide en $\beta(f)$, donc la **plus petite** $v_g$ (D faux).
- Sous 15 GHz, le TEM se propage toujours (E faux).""",
    ["Dispersion", "Fréquence de coupure"], figure=FIG_DISPERSION, multiple=True, melanger=False)

e.num("e9", r"""Un mode est utilisé à $f=f_c/2$ dans un guide à plaques parallèles (air, $h=1$ cm, $k_c=\pi/h$). Calculer son atténuation $\alpha=\sqrt{k_c^2-k^2}$, en dB/mm.""",
      2.36, r"""$k_c=\pi/h=314$ m$^{-1}$ et $k=k_c\,f/f_c=k_c/2$, donc
$$\alpha=k_c\sqrt{1-\tfrac14}=314\times0{,}866=272\ \text{Np/m}.$$
En dB : $8{,}686\times272\simeq2363$ dB/m, soit **2,36 dB/mm**. Après 1 cm, le champ est atténué de plus de 23 dB : un mode évanescent ne s'étend que sur quelques millimètres autour d'une discontinuité. C'est le principe des filtres et des atténuateurs « sous la coupure » (fenêtres grillagées des fours à micro-ondes).""",
      unite="dB/mm", tol_rel=0.02, notions=["Mode évanescent"])

e.num("e10", r"""Guide rectangulaire WR-90 (air, largeur $a=22{,}86$ mm). Le mode fondamental TE$_{10}$ a pour fréquence de coupure $f_c=\dfrac{c}{2a}$. Calculer $f_c$ en GHz.""",
      6.56, r"""$$f_c=\frac{3\cdot10^8}{2\times22{,}86\cdot10^{-3}}\simeq6{,}56\ \text{GHz}.$$
Même formule que pour les plaques parallèles : le TE$_{10}$ s'interprète comme des ondes planes qui rebondissent sur les petites parois distantes de $a$. Le mode suivant, TE$_{20}$ ($f_c=c/a$), coupe à 13,1 GHz : la bande monomode d'usage est 8,2–12,4 GHz (bande X).""",
      unite="GHz", tol_rel=0.01, notions=["Fréquence de coupure"])

e.num("e11", r"""Guide SIW (schéma) : deux rangées de vias de diamètre $d=1$ mm, au pas $s=2$ mm, espacées de $w=10$ mm (d'axe à axe), dans un substrat $\varepsilon_r=2{,}2$. Avec $w_{SIW}\simeq w-d^2/s$ et $f_c=\dfrac{c}{2w_{SIW}\sqrt{\varepsilon_r}}$, calculer la fréquence de coupure du mode fondamental, en GHz.""",
      10.65, r"""Largeur équivalente : $w_{SIW}=10-\frac{1^2}{2}=9{,}5$ mm (les vias, non jointifs, laissent « déborder » un peu le champ : le guide équivalent est un peu plus étroit que l'entraxe).
$$f_c=\frac{3\cdot10^8}{2\times9{,}5\cdot10^{-3}\times\sqrt{2{,}2}}=\frac{3\cdot10^8}{0{,}02818}\simeq10{,}65\ \text{GHz}.$$
Le SIW reprend le comportement du guide rectangulaire (TE$_{10}$, coupure, pas de TEM) dans un circuit imprimé, avec des pertes par rayonnement faibles si $s$ est petit devant $\lambda_g$.""",
      unite="GHz", tol_rel=0.02, notions=["Fréquence de coupure", "SIW"], figure=FIG_SIW)

e.q("e12", r"""On envoie une impulsion courte, de spectre centré à $1{,}1f_c$, dans un long guide (mode fondamental). Qu'observe-t-on à la sortie ?""",
    [r"Une impulsion étalée : les composantes proches de la coupure arrivent avec beaucoup de retard ($v_g\to0$) ; certaines, sous $f_c$, ne passent pas",
     r"L'impulsion identique, simplement retardée de $\ell/c$",
     r"L'impulsion identique, en avance car $v_\varphi>c$",
     r"Rien, car le guide bloque toutes les impulsions"],
    0, r"""À $1{,}1f_c$, $v_g=c\sqrt{1-1/1{,}21}=0{,}42c$, mais $v_g$ varie très vite avec $f$ : à $1{,}05f_c$ elle tombe à $0{,}30c$, à $1{,}2f_c$ elle monte à $0{,}55c$. Les différentes composantes arrivent à des instants très différents : **étalement** (dispersion).
Les composantes sous $f_c$ sont évanescentes : elles ne traversent pas un long guide (filtrage passe-haut). L'énergie va à $v_g<c$ : aucune avance « supraluminique ». D'où la règle de travailler nettement au-dessus de la coupure.""",
    ["Dispersion", "Vitesses de phase et de groupe"])
