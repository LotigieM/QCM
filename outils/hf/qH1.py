from commun import Fichier

F = Fichier("HF_H1_Lignes_propagation", "h1", "H1 — Lignes de transmission : modèle et propagation", page=2)

FIG_CELLULE = r"""
\begin{circuitikz}[line width=0.6pt]
\draw (0,2) node[left]{$I(x)\to$} to[short,o-] (0.4,2)
  to[R, l=$(1)$] (2.4,2) to[L, l=$(2)$] (4.4,2) to[short,-o] (7,2);
\draw (0,0) to[short,o-o] (7,0);
\draw (4.8,2) to[R, l_=$(3)$, *-*] (4.8,0);
\draw (6.1,2) to[C, l_=$(4)$, *-*] (6.1,0);
\draw (0,0.25) -- (0,1.75); \node[left] at (0,1) {$V(x)$};
\draw (7,0.25) -- (7,1.75); \node[right] at (7,1) {$V(x+\Delta x)$};
\draw[cote] (0.05,-0.45) -- node[below]{$\Delta x$} (6.95,-0.45);
\end{circuitikz}
"""

FIG_ONDES = r"""
\begin{tikzpicture}
\draw[ligne] (0,1) -- (6,1); \draw[ligne] (0,0) -- (6,0);
\draw (6,1) -- (6.6,1); \draw (6,0) -- (6.6,0);
\draw[fill=white] (6.3,0.2) rectangle (6.9,0.8); \node at (6.6,0.5) {$Z_L$};
\draw (6.6,1) -- (6.6,0.8); \draw (6.6,0) -- (6.6,0.2);
\node at (3,0.5) {$Z_c,\ k$};
\draw[->] (0.6,1.35) -- node[above]{$V_0^+e^{-jkx}$} (2.6,1.35);
\draw[<-] (3.6,1.35) -- node[above]{$V_0^-e^{+jkx}$} (5.6,1.35);
\draw[->] (-0.2,-0.5) -- (6.9,-0.5) node[right]{$x$};
\draw (0,-0.42) -- (0,-0.58) node[below]{$-\ell$};
\draw (6,-0.42) -- (6,-0.58) node[below]{$0$};
\end{tikzpicture}
"""

FIG_MICROSTRIP = r"""
\begin{tikzpicture}[scale=1.1]
\fill[black!12] (0,0) rectangle (6,1);
\draw[line width=1.6pt] (0,0) -- (6,0);
\fill (2.4,1) rectangle (3.6,1.12);
\node[right,font=\footnotesize] at (6.05,0.5) {substrat $\varepsilon_r$};
\node[right,font=\footnotesize] at (6.05,0) {plan de masse};
\node[above,font=\footnotesize] at (3,1.2) {piste, largeur $w$};
\draw[cote] (-0.25,0) -- node[left]{$h$} (-0.25,1);
\foreach \x in {2.55,2.8,3.05,3.3,3.45} \draw[->,thin] (\x,1) -- (\x,0.05);
\draw[->,thin] (2.4,1.06) to[out=170,in=90] (1.3,0.05);
\draw[->,thin] (3.6,1.06) to[out=10,in=90] (4.7,0.05);
\draw[->,thin] (2.45,1.12) to[out=150,in=80] (0.7,0.05);
\draw[->,thin] (3.55,1.12) to[out=30,in=100] (5.3,0.05);
\node[font=\footnotesize] at (0.6,1.5) {air $(\varepsilon_0)$};
\end{tikzpicture}
"""

FIG_ECHO = r"""
\begin{tikzpicture}
\draw[->] (0,0) -- (7.2,0) node[right]{$t$ (ns)};
\draw[->] (0,-0.2) -- (0,2.4) node[above]{$v_e(t)$ (V)};
\draw[very thick] (0,0) -- (0.05,0) -- (0.05,1) -- (4,1) -- (4,2) -- (6.8,2);
\draw[densely dashed] (0,1) node[left]{$1$} -- (0.05,1);
\draw[densely dashed] (0,2) node[left]{$2$} -- (4,2);
\draw[densely dashed] (4,0) node[below]{$12$} -- (4,1);
\node[below] at (0.05,0) {$0$};
\node[font=\footnotesize, align=center] at (2,1.45) {onde incidente seule};
\node[font=\footnotesize, align=center] at (5.4,2.35) {incidente + réfléchie};
\end{tikzpicture}
"""

c = F.chapitre("cours", "1.0 Questions de cours")

c.q("c1", r"""On modélise une ligne de transmission par une cellule de longueur $\Delta x$ (schéma). Quelle attribution des éléments (1) à (4) est correcte ?""",
    [r"(1) $R'\Delta x$, (2) $L'\Delta x$ en série ; (3) $G'\Delta x$, (4) $C'\Delta x$ en parallèle",
     r"(1) $G'\Delta x$, (2) $C'\Delta x$ en série ; (3) $R'\Delta x$, (4) $L'\Delta x$ en parallèle",
     r"(1) $R'\Delta x$, (2) $C'\Delta x$ en série ; (3) $G'\Delta x$, (4) $L'\Delta x$ en parallèle",
     r"(1) $R'\Delta x$, (2) $L'\Delta x$ en série ; (3) $R'\Delta x$, (4) $C'\Delta x$ en parallèle"],
    0, r"""Chaque élément traduit un phénomène physique **par unité de longueur** (p.u.l.) :
- $L'$ (H/m) : le courant qui circule dans les conducteurs crée un flux magnétique : **en série** sur le trajet du courant ;
- $R'$ (Ω/m) : résistance des conducteurs (effet de peau) : **en série** aussi ;
- $C'$ (F/m) : les deux conducteurs portent des charges opposées : **entre** les conducteurs, donc en parallèle ;
- $G'$ (S/m) : fuite à travers le diélectrique imparfait : également **entre** les conducteurs.
On en déduit $Z'=R'+j\omega L'$ (série) et $Y'=G'+j\omega C'$ (parallèle).""",
    ["Modèle de ligne"], figure=FIG_CELLULE, melanger=False)

c.q("c2", r"""Les équations des télégraphistes s'écrivent $\dfrac{\mathrm dV}{\mathrm dx}=-Z'I$ et $\dfrac{\mathrm dI}{\mathrm dx}=-Y'V$. Quelle équation vérifie $V(x)$ ?""",
    [r"$\dfrac{\mathrm d^2V}{\mathrm dx^2}+k^2V=0$ avec $k^2=-Z'Y'$",
     r"$\dfrac{\mathrm d^2V}{\mathrm dx^2}+k^2V=0$ avec $k^2=Z'Y'$",
     r"$\dfrac{\mathrm dV}{\mathrm dx}+kV=0$ avec $k=\sqrt{Z'Y'}$",
     r"$\dfrac{\mathrm d^2V}{\mathrm dx^2}=0$ (la tension varie linéairement)"],
    0, r"""On dérive la première équation et on remplace $\frac{\mathrm dI}{\mathrm dx}$ par la seconde :
$$\frac{\mathrm d^2V}{\mathrm dx^2}=-Z'\frac{\mathrm dI}{\mathrm dx}=Z'Y'V\quad\Rightarrow\quad\frac{\mathrm d^2V}{\mathrm dx^2}+k^2V=0,\ \ k^2=-Z'Y'.$$
Vérification sans pertes : $Z'Y'=(j\omega L')(j\omega C')=-\omega^2L'C'$, donc $k^2=\omega^2L'C'>0$ et $k=\omega\sqrt{L'C'}$ est bien réel (propagation sans atténuation). Avec le signe $+$, on trouverait un $k$ imaginaire pur, c'est-à-dire une onde qui ne se propage pas.""",
    ["Équations des télégraphistes"])

c.q("c3", r"""Dans $V(x)=V_0^+e^{-jkx}+V_0^-e^{+jkx}$ (convention temporelle $e^{j\omega t}$, $k$ réel positif), que représente chaque terme ?""",
    [r"$V_0^+e^{-jkx}$ se propage vers les $x$ croissants, $V_0^-e^{+jkx}$ vers les $x$ décroissants",
     r"$V_0^+e^{-jkx}$ se propage vers les $x$ décroissants, $V_0^-e^{+jkx}$ vers les $x$ croissants",
     r"Les deux termes se propagent vers les $x$ croissants, à des vitesses différentes",
     r"Ce sont deux ondes stationnaires qui ne se propagent pas"],
    0, r"""Avec la dépendance temporelle, le premier terme vaut $V_0^+e^{j(\omega t-kx)}$ : sa phase est constante quand $\omega t-kx=$ cte, soit $x=\frac{\omega}{k}t+$ cte, qui **augmente** avec $t$. C'est l'onde **propagative** (incidente).
Le second, $e^{j(\omega t+kx)}$, a une phase constante pour $x=-\frac{\omega}{k}t+$ cte : il remonte vers les $x$ décroissants, c'est l'onde **rétro-propagative** (réfléchie). Leur somme forme une onde stationnaire seulement si elles ont la même amplitude.""",
    ["Ondes propagative et rétro-propagative"], figure=FIG_ONDES)

c.q("c4", r"""Le courant sur la ligne s'écrit $I(x)=\dfrac{1}{Z_c}\big(V_0^+e^{-jkx}-V_0^-e^{+jkx}\big)$. D'où vient le signe **moins** devant l'onde rétro-propagative ?""",
    [r"L'onde réfléchie transporte la puissance dans l'autre sens : pour une même tension, son courant est de sens opposé",
     r"C'est une convention arbitraire, on pourrait mettre un $+$",
     r"Il vient des pertes de la ligne et disparaît si $R'=G'=0$",
     r"Il traduit le fait que $Z_c$ est négative pour l'onde réfléchie"],
    0, r"""En dérivant $V$ et en utilisant $\frac{\mathrm dV}{\mathrm dx}=-Z'I$ :
$$I=-\frac{1}{Z'}\frac{\mathrm dV}{\mathrm dx}=\frac{jk}{Z'}\big(V_0^+e^{-jkx}-V_0^-e^{+jkx}\big),\qquad \frac{jk}{Z'}=\frac1{Z_c}.$$
Le signe vient donc de la dérivée de $e^{+jkx}$ : ce n'est pas une convention, et il existe avec ou sans pertes. Physiquement, chaque onde vérifie $V/I=\pm Z_c$ selon son sens : la puissance $\frac12\Re(VI^*)$ de l'onde réfléchie est **négative** (elle va vers le générateur).
Conséquence importante : $V^+$ et $V^-$ s'**ajoutent** dans $V$ mais se **soustraient** dans $I$, d'où un rapport $V/I$ qui varie le long de la ligne.""",
    ["Impédance caractéristique", "Ondes propagative et rétro-propagative"])

c.q("c5", r"""Pour une ligne **sans pertes**, quelles relations sont vraies ?""",
    [r"$Z_c=\sqrt{L'/C'}$", r"$v=\dfrac{1}{\sqrt{L'C'}}$", r"$k=\omega\sqrt{L'C'}$",
     r"$Z_c=\sqrt{L'C'}$", r"$Z_c$ dépend de la longueur de la ligne"],
    [0, 1, 2], r"""Avec $R'=G'=0$ : $Z_c=\sqrt{Z'/Y'}=\sqrt{\frac{j\omega L'}{j\omega C'}}=\sqrt{L'/C'}$ (réelle, indépendante de $\omega$) ; $k=\omega\sqrt{L'C'}$, donc $v=\omega/k=1/\sqrt{L'C'}$.
$\sqrt{L'C'}$ a la dimension d'un temps par mètre (c'est $1/v$), pas d'une impédance.
$Z_c$ est une propriété **locale** de la section transverse (géométrie, matériaux) : elle ne dépend **pas** de la longueur. Une ligne de 1 cm ou de 1 km en 50 Ω a la même $Z_c$.""",
    ["Impédance caractéristique", "Vitesse de propagation"], multiple=True)

c.q("c6", r"""Une ligne sans pertes a une impédance caractéristique $Z_c=50\ \Omega$ réelle. Quelle affirmation est correcte ?""",
    [r"Une ligne **infiniment longue** (ou fermée sur $50\ \Omega$) présente une impédance d'entrée de $50\ \Omega$, sans dissiper elle-même de puissance",
     r"La ligne dissipe de la puissance comme une résistance de $50\ \Omega$",
     r"La ligne se comporte comme une résistance de $50\ \Omega$ quelle que soit la charge placée au bout",
     r"$Z_c$ est la résistance mesurée à l'ohmmètre entre les deux conducteurs"],
    0, r"""$Z_c$ est le rapport $V^+/I^+$ d'une onde **progressive seule**. Si aucune onde ne revient (ligne infinie ou charge adaptée $Z_L=Z_c$), la source voit $Z_c$ : la puissance qu'elle fournit est **transportée** vers la charge, pas dissipée dans la ligne (sans pertes).
Si la charge est différente de $Z_c$, une onde réfléchie apparaît et l'impédance d'entrée n'est plus $Z_c$ (voir impédance ramenée).
À l'ohmmètre (continu), on mesure la résistance de fuite du diélectrique, quasi infinie : $Z_c$ n'a rien à voir avec une résistance de matériau.""",
    ["Impédance caractéristique"])

c.q("c7", r"""Ligne **microstrip** (schéma) sur un substrat de permittivité $\varepsilon_r$. Quelles affirmations sur la permittivité effective $\varepsilon_e$ sont vraies ?""",
    [r"$\dfrac{1+\varepsilon_r}{2}\le\varepsilon_e<\varepsilon_r$",
     r"$\varepsilon_e$ est d'autant plus proche de $\varepsilon_r$ que la piste est large",
     r"$\lambda_g=\lambda_0/\sqrt{\varepsilon_e}$ et non $\lambda_0/\sqrt{\varepsilon_r}$",
     r"$\varepsilon_e>\varepsilon_r$ car le champ se concentre sous la piste",
     r"$\varepsilon_e=\varepsilon_r$ dès que la piste est plus large que $h$"],
    [0, 1, 2], r"""Une partie des lignes de champ passe **dans l'air** au-dessus du substrat. L'onde se propage comme dans un milieu homogène fictif de permittivité $\varepsilon_e$, intermédiaire entre 1 (air) et $\varepsilon_r$.
- Piste très étroite : environ la moitié du champ dans l'air, $\varepsilon_e\to\frac{1+\varepsilon_r}{2}$ ;
- piste très large : presque tout le champ dans le substrat, $\varepsilon_e\to\varepsilon_r$ sans jamais l'atteindre (il reste toujours des lignes de bord dans l'air).
Toutes les longueurs d'onde guidées se calculent avec $\varepsilon_e$ : $v=c/\sqrt{\varepsilon_e}$, $\lambda_g=\lambda_0/\sqrt{\varepsilon_e}$. Diviser par $\sqrt{\varepsilon_r}$ donne des lignes trop courtes.""",
    ["Permittivité effective", "Microstrip"], figure=FIG_MICROSTRIP, multiple=True)

c.q("c8", r"""Une ligne a des pertes ($R'\neq0$, $G'\neq0$). On note $k=\beta-j\alpha$. Quelle est la signification de $\alpha$ et de $\beta$ ?""",
    [r"$\beta$ : constante de phase (rad/m) ; $\alpha$ : constante d'atténuation (Np/m), l'amplitude décroît en $e^{-\alpha x}$",
     r"$\alpha$ : constante de phase ; $\beta$ : constante d'atténuation",
     r"$\alpha$ : angle de réflexion ; $\beta$ : vitesse de phase",
     r"$\beta$ : atténuation en dB/m ; $\alpha$ : déphasage en degrés/m"],
    0, r"""$e^{-jkx}=e^{-j(\beta-j\alpha)x}=e^{-j\beta x}\,e^{-\alpha x}$ : le facteur $e^{-j\beta x}$ fait tourner la phase ($\beta=2\pi/\lambda_g$), le facteur réel $e^{-\alpha x}$ fait décroître l'amplitude.
$\alpha$ s'exprime en **népers par mètre** ; pour passer en dB : $20\log_{10}(e^{\alpha x})=8{,}686\,\alpha x$ dB.""",
    ["Ligne avec pertes"], page=3)

c.q("c9", r"""Ligne à **faibles pertes**, d'impédance caractéristique (sans pertes) $Z_{c0}=\sqrt{L'/C'}$. Quelle est l'expression approchée de la constante d'atténuation ?""",
    [r"$\alpha\simeq\dfrac12\Big(\dfrac{R'}{Z_{c0}}+G'Z_{c0}\Big)$",
     r"$\alpha\simeq\dfrac12\big(R'Z_{c0}+G'/Z_{c0}\big)$",
     r"$\alpha\simeq R'+G'$",
     r"$\alpha\simeq\omega\sqrt{R'G'}$"],
    0, r"""On développe $k=\omega\sqrt{L'C'}\sqrt{(1+\frac{R'}{j\omega L'})(1+\frac{G'}{j\omega C'})}$ au premier ordre :
$$k\simeq\omega\sqrt{L'C'}\Big(1-\frac{j}{2}\Big(\frac{R'}{\omega L'}+\frac{G'}{\omega C'}\Big)\Big)\ \Rightarrow\ \alpha=\frac12\Big(R'\sqrt{\tfrac{C'}{L'}}+G'\sqrt{\tfrac{L'}{C'}}\Big)=\frac12\Big(\frac{R'}{Z_{c0}}+G'Z_{c0}\Big).$$
Contrôle d'homogénéité : $R'/Z_{c0}$ et $G'Z_{c0}$ sont en m$^{-1}$, alors que $R'Z_{c0}$ serait en Ω²/m. Les pertes **conducteurs** ($R'$) et **diélectrique** ($G'$) s'additionnent.""",
    ["Ligne avec pertes"], page=3)

c.q("c10", r"""Que dit la **condition de Heaviside** $\dfrac{R'}{L'}=\dfrac{G'}{C'}$ ?""",
    [r"La ligne a des pertes mais $Z_c$ est réelle et la propagation est non dispersive : $Z_c$ complexe implique des pertes, mais la réciproque est fausse",
     r"La ligne est sans pertes",
     r"$Z_c$ est imaginaire pure",
     r"L'onde ne peut plus se propager"],
    0, r"""Si $\frac{R'}{L'}=\frac{G'}{C'}$, alors $\frac{R'+j\omega L'}{G'+j\omega C'}=\frac{L'}{C'}\cdot\frac{R'/L'+j\omega}{G'/C'+j\omega}=\frac{L'}{C'}$ : $Z_c=\sqrt{L'/C'}$ est **réelle**, bien que $\alpha\neq0$.
De même $k=-j\sqrt{(R'+j\omega L')(G'+j\omega C')}$ devient $\omega\sqrt{L'C'}-j\sqrt{R'G'}$ : $\beta$ est proportionnel à $\omega$ (pas de dispersion) et $\alpha$ ne dépend pas de la fréquence (pas de déformation des signaux).
Conclusion : « $Z_c$ complexe $\Rightarrow$ pertes » est vrai, mais « $Z_c$ réelle $\Rightarrow$ sans pertes » est **faux**.""",
    ["Ligne avec pertes", "Impédance caractéristique"], page=3)

c.q("c11", r"""Quand peut-on se passer du modèle « ligne de transmission » et relier une charge par un simple fil (modèle localisé) ?""",
    [r"Quand la longueur de la liaison est très petite devant la longueur d'onde guidée ($\ell\ll\lambda_g$, typiquement $<\lambda_g/20$)",
     r"Quand la ligne est sans pertes",
     r"Quand la charge est purement résistive",
     r"Jamais en hyperfréquences, et toujours à basse fréquence quelle que soit la longueur"],
    0, r"""Le déphasage introduit par la ligne vaut $\beta\ell=2\pi\ell/\lambda_g$. S'il est négligeable, tous les points de la liaison sont au même potentiel à chaque instant : la théorie des circuits (Kirchhoff) s'applique.
À 50 Hz, $\lambda=6000$ km : une ligne électrique de 1000 km est déjà « longue ». À 10 GHz sur un circuit imprimé, $\lambda_g\approx2$ cm : une piste de 5 mm ne l'est plus. C'est le rapport $\ell/\lambda_g$ qui compte, pas la fréquence seule ni la nature de la charge.""",
    ["Modèle de ligne"])

c.q("c12", r"""Pourquoi, dans une ligne sans pertes de type TEM (coaxial rempli d'un diélectrique homogène), un signal large bande n'est-il **pas déformé** pendant la propagation ?""",
    [r"Car $k=\omega\sqrt{L'C'}$ est proportionnel à $\omega$ : toutes les fréquences vont à la même vitesse $v=1/\sqrt{L'C'}$",
     r"Car l'impédance caractéristique vaut 50 Ω",
     r"Car les hautes fréquences sont atténuées",
     r"Car l'onde réfléchie compense la déformation"],
    0, r"""La déformation (dispersion) apparaît quand la vitesse de phase dépend de la fréquence. Ici $v=\omega/k=1/\sqrt{L'C'}$ est indépendante de $\omega$ : chaque composante spectrale subit le même retard $\ell/v$, le signal arrive simplement décalé dans le temps.
Ce n'est plus vrai avec des pertes quelconques (sauf condition de Heaviside), ni dans un guide d'ondes (modes TE/TM dispersifs), ni rigoureusement en microstrip ($\varepsilon_e$ varie un peu avec $f$).""",
    ["Vitesse de propagation", "Dispersion"])

e = F.chapitre("exos", "1.1 Exercices")

e.num("e1", r"""Une ligne sans pertes a pour paramètres linéiques $L'=250\ \text{nH/m}$ et $C'=100\ \text{pF/m}$. Calculer son impédance caractéristique $Z_c$.""",
      50, r"""$$Z_c=\sqrt{\frac{L'}{C'}}=\sqrt{\frac{250\cdot10^{-9}}{100\cdot10^{-12}}}=\sqrt{2500}=50\ \Omega.$$
Piège d'unités : nH $=10^{-9}$ H et pF $=10^{-12}$ F ; le rapport vaut $2{,}5\cdot10^{3}$ Ω².""",
      unite="Ω", tol_rel=0.01, notions=["Impédance caractéristique"])

e.num("e2", r"""Une ligne sans pertes a pour paramètres linéiques $L'=250\ \text{nH/m}$ et $C'=100\ \text{pF/m}$. Calculer la vitesse de propagation $v$, en $10^8$ m/s.""",
      2.0, r"""$$v=\frac{1}{\sqrt{L'C'}}=\frac{1}{\sqrt{2{,}5\cdot10^{-7}\times10^{-10}}}=\frac{1}{\sqrt{2{,}5\cdot10^{-17}}}=\frac{1}{5\cdot10^{-9}}=2\cdot10^8\ \text{m/s}.$$
Cela correspond à $\varepsilon_e=(c/v)^2=2{,}25$ (polyéthylène d'un câble coaxial). On remarque que $v\,Z_c=1/C'$ et $Z_c/v=L'$ : deux grandeurs suffisent à décrire la ligne sans pertes.""",
      unite="×10⁸ m/s", tol_rel=0.02, notions=["Vitesse de propagation"])

e.num("e3", r"""Un câble coaxial a $Z_c=75\ \Omega$ et une vitesse de propagation $v=2\cdot10^8$ m/s. Que vaut sa capacité linéique $C'$ ?""",
      66.7, r"""Des deux relations $Z_c=\sqrt{L'/C'}$ et $v=1/\sqrt{L'C'}$ on tire, en faisant le produit :
$$Z_c\,v=\frac{1}{C'}\ \Rightarrow\ C'=\frac{1}{Z_cv}=\frac{1}{75\times2\cdot10^8}=6{,}67\cdot10^{-11}\ \text{F/m}=66{,}7\ \text{pF/m}.$$
Et en faisant le quotient : $L'=Z_c/v=375$ nH/m.""",
      unite="pF/m", tol_rel=0.02, notions=["Impédance caractéristique", "Vitesse de propagation"])

e.num("e4", r"""Une ligne microstrip sur FR4 a une permittivité effective $\varepsilon_e=3{,}3$. Calculer la longueur d'onde guidée $\lambda_g$ à $f=5{,}8$ GHz ($c=3\cdot10^8$ m/s).""",
      28.5, r"""$$\lambda_0=\frac{c}{f}=\frac{3\cdot10^8}{5{,}8\cdot10^9}=51{,}7\ \text{mm},\qquad \lambda_g=\frac{\lambda_0}{\sqrt{\varepsilon_e}}=\frac{51{,}7}{1{,}817}\simeq28{,}5\ \text{mm}.$$
Erreur classique : diviser par $\sqrt{\varepsilon_r}$ ($\varepsilon_r\approx4{,}4$ pour le FR4), ce qui donnerait 24,7 mm, soit 13 % trop court : un transformateur $\lambda_g/4$ serait alors accordé à une mauvaise fréquence.""",
      unite="mm", tol_rel=0.02, notions=["Permittivité effective", "Longueur d'onde guidée"])

e.q("e5", r"""Une alumine a $\varepsilon_r=9{,}8$. Pour une piste microstrip de largeur moyenne sur ce substrat, quelle valeur de permittivité effective est **plausible** ?""",
    [r"$\varepsilon_e\approx6{,}7$", r"$\varepsilon_e\approx3{,}1$", r"$\varepsilon_e\approx9{,}8$", r"$\varepsilon_e\approx11$"],
    0, r"""Les bornes sont $\frac{1+\varepsilon_r}{2}=5{,}4\le\varepsilon_e<9{,}8$.
- 3,1 (≈ $\sqrt{9{,}8}$) est sous la borne basse : c'est une confusion entre $\varepsilon$ et $\sqrt\varepsilon$ ;
- 9,8 n'est jamais atteint (il reste du champ dans l'air) ;
- 11 est impossible : on ne peut pas faire « mieux » que le substrat seul.
Seul 6,7 est dans l'intervalle.""",
    ["Permittivité effective"])

e.num("e6", r"""Une ligne sans pertes de longueur $\ell=30$ cm a une vitesse de propagation $v=2\cdot10^8$ m/s. À $f=1$ GHz, combien vaut sa **longueur électrique** $\ell/\lambda_g$ ?""",
      1.5, r"""$\lambda_g=v/f=2\cdot10^8/10^9=0{,}20$ m, donc $\ell/\lambda_g=0{,}30/0{,}20=1{,}5$.
Le déphasage introduit est $\beta\ell=2\pi\times1{,}5=3\pi$ rad, soit 540°. Comme l'impédance ramenée est périodique de période $\lambda_g/2$, cette ligne est vue comme une ligne de longueur nulle : elle est **transparente** à 1 GHz (mais seulement à cette fréquence).""",
      unite="λg", tol_rel=0.01, notions=["Longueur d'onde guidée"])

e.num("e7", r"""Une ligne a une constante d'atténuation $\alpha=0{,}05$ Np/m. Quelle atténuation (en dB) subit une onde sur une longueur de 10 m ?""",
      4.34, r"""Sur 10 m, l'amplitude est multipliée par $e^{-\alpha\ell}=e^{-0{,}5}=0{,}607$. En dB :
$$A=20\log_{10}(e^{\alpha\ell})=8{,}686\,\alpha\ell=8{,}686\times0{,}5\simeq4{,}34\ \text{dB}.$$
(1 Np $=8{,}686$ dB.) La puissance est multipliée par $e^{-2\alpha\ell}=0{,}37$.""",
      unite="dB", tol_rel=0.02, notions=["Ligne avec pertes"], page=3)

e.num("e8", r"""Ligne à faibles pertes : $Z_{c0}=50\ \Omega$, $R'=0{,}5\ \Omega/\text{m}$, diélectrique parfait ($G'=0$). Quelle est l'atténuation sur 100 m, en dB ?""",
      4.34, r"""$$\alpha\simeq\frac12\Big(\frac{R'}{Z_{c0}}+G'Z_{c0}\Big)=\frac{0{,}5}{2\times50}=5\cdot10^{-3}\ \text{Np/m}.$$
Sur 100 m : $\alpha\ell=0{,}5$ Np, soit $8{,}686\times0{,}5\simeq4{,}34$ dB.
Remarque : pour un même $R'$, une ligne de plus forte $Z_{c0}$ atténue moins (le courant y est plus faible pour la même puissance).""",
      unite="dB", tol_rel=0.02, notions=["Ligne avec pertes"], page=3)

e.num("e9", r"""Une ligne a $L'=250$ nH/m, $C'=100$ pF/m et $R'=0{,}1\ \Omega$/m. Quelle conductance linéique $G'$ faudrait-il pour vérifier la **condition de Heaviside** (ligne sans distorsion) ? Réponse en µS/m.""",
      40, r"""Condition de Heaviside : $\dfrac{R'}{L'}=\dfrac{G'}{C'}\Rightarrow G'=\dfrac{R'C'}{L'}=\dfrac{0{,}1\times10^{-10}}{2{,}5\cdot10^{-7}}=4\cdot10^{-5}$ S/m $=40$ µS/m.
On a alors $Z_c=\sqrt{L'/C'}=50\ \Omega$ réelle et $\alpha=\sqrt{R'G'}=\sqrt{0{,}1\times4\cdot10^{-5}}=2\cdot10^{-3}$ Np/m, indépendant de la fréquence. Historiquement, on « chargeait » les lignes téléphoniques par des bobines pour augmenter $L'$ et s'approcher de cette condition.""",
      unite="µS/m", tol_rel=0.02, notions=["Ligne avec pertes"], page=3)

e.num("e10", r"""On mesure la tension à l'entrée d'une ligne de longueur $\ell$ alimentée par un échelon (schéma). L'onde réfléchie par l'extrémité ouverte revient à $t=12$ ns. Le câble a $\varepsilon_e=2{,}25$. Quelle est sa longueur $\ell$, en mètres ?""",
      1.2, r"""La vitesse vaut $v=c/\sqrt{\varepsilon_e}=3\cdot10^8/1{,}5=2\cdot10^8$ m/s. L'écho fait un **aller-retour** :
$$t=\frac{2\ell}{v}\Rightarrow\ell=\frac{vt}{2}=\frac{2\cdot10^8\times12\cdot10^{-9}}{2}=1{,}2\ \text{m}.$$
Le doublement de la tension ($1\to2$ V) confirme une extrémité **ouverte** ($\Gamma=+1$). C'est le principe de la réflectométrie temporelle (TDR) qui localise un défaut sur un câble. Oublier le facteur 2 de l'aller-retour donne 2,4 m.""",
      unite="m", tol_rel=0.02, notions=["Vitesse de propagation", "Réflexion"], figure=FIG_ECHO)

e.q("e11", r"""Ligne sans pertes $Z_c=50\ \Omega$. On double $L'$ et on double $C'$ (par exemple en remplissant un coaxial d'un matériau magnétique et diélectrique). Que deviennent $Z_c$ et $v$ ?""",
    [r"$Z_c$ inchangée, $v$ divisée par 2", r"$Z_c$ doublée, $v$ inchangée", r"$Z_c$ et $v$ inchangées",
     r"$Z_c$ divisée par 2, $v$ divisée par 2"],
    0, r"""$Z_c=\sqrt{L'/C'}$ : le rapport ne change pas, $Z_c=50\ \Omega$.
$v=1/\sqrt{L'C'}$ : le produit est multiplié par 4, donc $v$ est **divisée par 2**.
Intérêt : on raccourcit physiquement les lignes (miniaturisation, lignes à retard) sans changer leur adaptation. C'est aussi pourquoi $Z_c$ et $v$ sont deux informations indépendantes sur la ligne.""",
    ["Impédance caractéristique", "Vitesse de propagation"])

e.q("e12", r"""Ligne avec pertes : $R'=2\ \Omega/\text{m}$, $L'=250$ nH/m, $G'=0$, $C'=100$ pF/m, à $f=1$ MHz. Quelle affirmation est correcte ?""",
    [r"$R'$ est comparable à $\omega L'\approx1{,}6\ \Omega/\text{m}$ : $Z_c$ est nettement complexe, l'approximation « faibles pertes » ne s'applique pas",
     r"$R'\ll\omega L'$ : la ligne est à faibles pertes et $Z_c\simeq50\ \Omega$ réelle",
     r"$G'=0$ donc $Z_c$ est réelle",
     r"$Z_c$ ne dépend jamais de la fréquence"],
    0, r"""$\omega L'=2\pi\times10^6\times2{,}5\cdot10^{-7}\simeq1{,}57\ \Omega/\text{m}$, du même ordre que $R'=2\ \Omega/\text{m}$.
$$Z_c=\sqrt{\frac{R'+j\omega L'}{j\omega C'}}=50\sqrt{1+\frac{R'}{j\omega L'}}=50\sqrt{1-1{,}27j}$$
qui a un argument d'environ $-26°$ : nettement complexe. L'approximation « faibles pertes » suppose $R'\ll\omega L'$ et $G'\ll\omega C'$ ; c'est le cas en hyperfréquences ($\omega L'$ y est mille fois plus grand) mais pas ici, à basse fréquence.
$G'=0$ ne suffit pas : il faudrait $R'/L'=G'/C'$ (Heaviside), donc ici $R'=0$.""",
    ["Ligne avec pertes", "Impédance caractéristique"], page=3)
