from commun import Fichier

F = Fichier("HF_H10_Diffusion_SER_radar", "h10", "H10 — Diffusion, SER et radar", page=27)

FIG_RADAR = r"""
\begin{tikzpicture}[scale=0.9]
\draw[thick,fill=black!6] (0,-0.5) rectangle (1.5,0.5); \node[font=\small] at (0.75,0) {TX/RX};
\draw[very thick] (1.9,-0.8) arc[start angle=-60,end angle=60,radius=0.92]; \node[font=\small,below] at (1.9,-0.8) {$G$};
\draw[->,very thick] (2.6,0.25) -- node[above,font=\small]{aller} (7.6,0.25);
\draw[<-,very thick,densely dashed] (2.6,-0.25) -- node[below,font=\small]{retour} (7.6,-0.25);
\draw[thick,fill=black!15] (8.3,0) ellipse (0.55 and 0.35); \node[font=\small] at (8.3,0) {$\sigma$};
\draw[cote] (2,-1.6) -- node[below]{$R$} (8.3,-1.6);
\end{tikzpicture}
"""

FIG_PLAQUE = r"""
\begin{tikzpicture}
\draw[line width=2.5pt] (0,-1.2) -- (0,1.2); \node[right,font=\small] at (0.1,1.1) {plaque $W$};
\draw[->,thick] (-3,0.6) -- (-0.15,0.6); \draw[->,thick] (-3,0) -- (-0.15,0); \draw[->,thick] (-3,-0.6) -- (-0.15,-0.6);
\node[font=\small] at (-1.8,0.95) {onde incidente};
\draw[->,thick,densely dashed] (-0.15,0.3) -- (-2.5,0.3);
\node[font=\small,align=center] at (-1.6,-1.25) {écho renvoyé\\vers le radar};
\end{tikzpicture}
"""

FIG_MONO = r"""
\begin{tikzpicture}[scale=0.85]
\draw[very thick] (0,0.2) -- (0,2); \draw[very thick] (0,-0.2) -- (0,-2);
\node[font=\small,left] at (-0.1,1.6) {moitié 2}; \node[font=\small,left] at (-0.1,-1.6) {moitié 3};
\draw[cote] (-1.9,1.1) -- node[left]{$d$} (-1.9,-1.1);
\draw[dotted] (-1.9,1.1) -- (0,1.1); \draw[dotted] (-1.9,-1.1) -- (0,-1.1);
\draw[thick] (0,1.1) -- (0.5,1.1) -- (0.5,-2.6);
\draw[thick] (0,-1.1) -- (1.3,-1.1) -- (1.3,-2.6);
\draw[densely dashed,black!50] (0,0) -- (4,0);
\draw[->,thick] (0,0) -- (15:4) node[right,font=\small]{cible};
\draw (2.2,0) arc[start angle=0,end angle=15,radius=2.2]; \node[font=\small] at (2.5,0.3) {$\theta$};
\draw[thick,fill=black!10] (0.1,-3.5) rectangle (3.9,-2.6); \node[font=\small] at (2.6,-3.05) {hybride $180^\circ$};
\draw[thick,->] (0.6,-3.5) -- (0.6,-4.0) node[below,font=\small]{$\Sigma\propto a_2+a_3$};
\draw[thick,->] (3.4,-3.5) -- (3.4,-4.0) node[below,font=\small]{$\Delta\propto a_3-a_2$};
\end{tikzpicture}
"""

c = F.chapitre("cours", "10.0 Questions de cours")

c.q("c1", r"""Un objet conducteur est éclairé par une onde. Comment calcule-t-on le champ **diffusé** ?""",
    [r"Champ total = incident + diffusé ; les courants induits $\mathbf J_s=\hat n\times\mathbf H_{tot}$ sur l'objet rayonnent le champ diffusé, comme une antenne",
     r"Le champ diffusé est égal au champ incident",
     r"Il n'y a pas de champ diffusé si l'objet est conducteur",
     r"On ne peut le calculer qu'expérimentalement"],
    0, r"""L'objet devient une **source secondaire** : on remplace l'obstacle par les courants surfaciques qu'il porte, puis on applique les outils du rayonnement (fonction de Green, champ lointain). Formulation exacte (EFIE) : chercher $\mathbf J$ tel que le champ électrique tangentiel total soit nul sur l'objet, résolue par la méthode des moments (solutions analytiques pour la sphère et le cylindre : Mie).""",
    ["Diffusion"])

c.q("c2", r"""Que dit l'approximation de l'**optique physique** et quand est-elle valable ?""",
    [r"$\mathbf J_{PO}\simeq2\,\hat n\times\mathbf H_{inc}$ sur la face éclairée, 0 à l'ombre ; valable pour des rayons de courbure grands devant $\lambda$ et loin de l'incidence rasante",
     r"$\mathbf J=0$ partout : l'objet est transparent",
     r"$\mathbf J_{PO}=\hat n\times\mathbf E_{inc}$ sur tout l'objet",
     r"Elle est exacte pour toute forme et toute fréquence"],
    0, r"""Localement, la surface éclairée est assimilée à un plan conducteur infini, sur lequel $\mathbf H_{tot}=2\mathbf H_{inc}$ tangentiellement (onde incidente + réfléchie). Cela suppose une surface grande et peu courbée devant $\lambda$ ; les bords, l'ombre et les incidences rasantes (ondes rampantes, diffraction) sont mal décrits.""",
    ["Diffusion", "Optique physique"])

c.q("c3", r"""Qu'est-ce que la **section équivalente radar** (SER) $\sigma$ d'une cible ?""",
    [r"La surface qui, interceptant l'onde et la rediffusant de façon isotrope, donnerait le même écho : $\sigma=4\pi R^2\dfrac{U_{scat}}{U_{inc}}$",
     r"La surface géométrique de la cible vue du radar",
     r"La surface de l'antenne du radar",
     r"Une grandeur indépendante de la fréquence et de l'angle"],
    0, r"""$\sigma$ est une surface **fictive** : une plaque de 1 m² face au radar à 10 GHz a $\sigma\approx1{,}4\cdot10^4$ m², alors qu'un avion furtif de plusieurs dizaines de m² peut avoir $\sigma<0{,}01$ m². Elle dépend fortement de l'angle de vue, de la fréquence et de la polarisation.""",
    ["SER"])

c.q("c4", r"""Quelles affirmations sur l'**équation du radar** monostatique $P_o=P_i\dfrac{G^2\lambda^2\sigma}{(4\pi)^3R^4}$ (schéma) sont vraies ?""",
    [r"Elle enchaîne deux propagations sphériques : aller en $1/R^2$, retour en $1/R^2$, d'où $1/R^4$",
     r"Le gain apparaît au carré car la même antenne émet et reçoit",
     r"Pour doubler la portée il faut multiplier la puissance par 16",
     r"Pour doubler la portée il suffit de doubler la puissance",
     r"$P_o$ décroît en $1/R^2$ comme dans Friis"],
    [0, 1, 2], r"""Démonstration : $U_{inc}=\frac{P_iG}{4\pi R^2}$ ; la cible rediffuse $\sigma U_{inc}$ comme une source isotrope, soit $U_{scat}=\frac{\sigma U_{inc}}{4\pi R^2}$ au radar ; on capte $A_e=\frac{G\lambda^2}{4\pi}$.
$R_{max}\propto P_i^{1/4}$ : la portée progresse très lentement avec la puissance. Pour doubler $R$ : $P_i\times16$, ou $G\times4$ (antenne deux fois plus large, ou fréquence doublée à antenne fixe).""",
    ["Équation du radar"], figure=FIG_RADAR, multiple=True)

c.q("c5", r"""Pourquoi une **plaque** métallique face au radar a-t-elle une SER énorme, $\sigma=\dfrac{4\pi A^2}{\lambda^2}$ ?""",
    [r"Elle rediffuse l'énergie interceptée comme une ouverture uniforme : $\sigma=D_{max}\times A$, avec $D_{max}=4\pi A/\lambda^2$ dirigée vers le radar",
     r"Parce qu'elle absorbe toute l'énergie",
     r"Parce que sa SER est égale à sa surface",
     r"Parce que la plaque est une antenne isotrope"],
    0, r"""La plaque intercepte $A\,U_{inc}$ et le réémet avec le diagramme d'une ouverture uniforme de surface $A$, dont la directivité vaut $4\pi A/\lambda^2$ dans la direction spéculaire (ici vers le radar). D'où $\sigma=A\times D_{max}=4\pi A^2/\lambda^2$, qui croît comme $f^2$.
Inclinée, la plaque renvoie l'écho ailleurs (direction spéculaire) et $\sigma$ s'effondre : c'est le principe des formes à facettes des avions furtifs.""",
    ["SER"], figure=FIG_PLAQUE)

c.q("c6", r"""Quelles affirmations sur les contributions à la SER d'un objet complexe sont vraies ?""",
    [r"À haute fréquence, les surfaces planes vues de face dominent ($\sigma\propto f^2$)",
     r"À basse fréquence, ce sont plutôt les arêtes et les formes courbes",
     r"On réduit la SER d'une plaque en l'inclinant ou en la couvrant d'un matériau absorbant",
     r"Une sphère de rayon $a\gg\lambda$ a une SER qui croît avec la fréquence",
     r"La SER ne dépend jamais de l'angle de vue"],
    [0, 1, 2], r"""Les plaques ont $\sigma\propto A^2/\lambda^2$, les cylindres $\propto aH^2/\lambda$, la sphère $\pi a^2$ **indépendant** de la fréquence (en régime optique), les arêtes $\approx H^2/\pi$. À haute fréquence, les plaques l'emportent donc nettement.
Furtivité : orienter les surfaces pour renvoyer l'écho loin du radar, et absorber le reste.""",
    ["SER"], multiple=True)

c.q("c7", r"""Radar **monopulse** (schéma) : deux demi-ouvertures distantes de $d$ alimentent un hybride 180°, qui fournit $\Sigma$ et $\Delta$. Quelles affirmations sont vraies ?""",
    [r"$|\Delta/\Sigma|=|\tan(\frac{\pi d}{\lambda}\sin\theta)|\simeq\frac{\pi d}{\lambda}\theta$ : on mesure l'écart angulaire de la cible",
     r"Le rapport ne dépend ni de la distance ni de la SER de la cible",
     r"$\Delta$ s'annule et change de signe dans l'axe, ce qui donne le côté de la cible",
     r"$\Sigma$ est nul dans l'axe", r"La mesure exige de balayer mécaniquement l'antenne"],
    [0, 1, 2], r"""Les deux moitiés reçoivent $a_{2,3}=Ae^{\pm j\frac{kd}2\sin\theta}$. La somme donne $\cos(\frac{kd}2\sin\theta)$ (maximale dans l'axe), la différence $\sin(\cdot)$ (nulle dans l'axe, impaire).
Le rapport élimine l'amplitude $A$, qui contient $R$ et $\sigma$ : une seule impulsion suffit à mesurer l'écart et son signe, d'où le nom. Au-delà de $|\theta|\approx\lambda/(2d)$, la tangente devient ambiguë.""",
    ["Monopulse"], figure=FIG_MONO, multiple=True, page=28)

c.q("c8", r"""Un radar éclaire un plan conducteur **infini** en incidence oblique. Pourquoi ne reçoit-il pas d'écho, alors qu'une plaque de taille finie en renvoie un ?""",
    [r"Le plan infini réfléchit seulement dans la direction spéculaire ; c'est la taille finie (diffraction, lobes de diffusion) qui renvoie de l'énergie vers le radar",
     r"Parce qu'un plan infini absorbe toute l'énergie",
     r"Parce que l'onde traverse le plan",
     r"Il reçoit un écho maximal dans les deux cas"],
    0, r"""Réflexion sur un plan infini : une onde plane repart dans la direction miroir, nulle part ailleurs. Une plaque finie a un diagramme de diffusion en sinus cardinal centré sur la direction spéculaire, avec des lobes : en monostatique oblique, on capte un lobe secondaire, d'où une SER beaucoup plus faible mais non nulle.""",
    ["Diffusion", "SER"], page=29)

e = F.chapitre("exos", "10.1 Exercices")

e.num("e1", r"""Quelle est la SER d'une sphère métallique de rayon $a=0{,}3$ m, éclairée à une fréquence telle que $a\gg\lambda$ ? Réponse en m².""",
      0.283, r"""En régime optique, $\sigma=\pi a^2=\pi\times0{,}09\simeq0{,}283$ m² : la sphère a la SER de sa section géométrique, quelle que soit la fréquence et l'angle. C'est pourquoi on l'utilise comme cible d'étalonnage.""",
      unite="m²", tol_rel=0.01, notions=["SER"])

e.num("e2", r"""Quelle est la SER d'une plaque carrée de $0{,}5\times0{,}5$ m vue de face à 3 GHz ? Réponse en m².""",
      78.5, r"""$\lambda=0{,}1$ m, $A=0{,}25$ m² : $\sigma=\dfrac{4\pi A^2}{\lambda^2}=\dfrac{4\pi\times0{,}0625}{0{,}01}\simeq78{,}5$ m².
314 fois sa surface réelle. À 10 GHz, elle serait 11 fois plus grande encore.""",
      unite="m²", tol_rel=0.01, notions=["SER"], figure=FIG_PLAQUE)

e.num("e3", r"""Un cylindre métallique (rayon $a=0{,}1$ m, hauteur $H=1$ m) est vu perpendiculairement à son axe à 10 GHz. Avec $\sigma=2\pi aH^2/\lambda$, que vaut sa SER, en m² ?""",
      20.9, r"""$\lambda=0{,}03$ m : $\sigma=\dfrac{2\pi\times0{,}1\times1}{0{,}03}\simeq20{,}9$ m².
Intermédiaire entre la sphère (courbe dans les deux directions) et la plaque (plane dans les deux) : le cylindre focalise dans une seule direction.""",
      unite="m²", tol_rel=0.01, notions=["SER"])

e.num("e4", r"""Radar monostatique : $G=30$ dBi, $P_i=1$ kW, 10 GHz, sensibilité $P_{min}=-100$ dBm. Quelle est la portée sur une cible de $\sigma=1$ m², en km ?""",
      8.21, r"""$G=1000$, $\lambda=0{,}03$ m, $P_{min}=10^{-13}$ W.
$$R_{max}=\Big(\frac{P_iG^2\lambda^2\sigma}{(4\pi)^3P_{min}}\Big)^{1/4}=\Big(\frac{10^3\times10^6\times9\cdot10^{-4}\times1}{1984\times10^{-13}}\Big)^{1/4}=(4{,}54\cdot10^{15})^{1/4}\simeq8{,}2\ \text{km}.$$
La racine quatrième rend la portée peu sensible aux erreurs sur $\sigma$ ou $P_{min}$ : $\sigma\times10$ ne donne que $\times1{,}78$.""",
      unite="km", tol_rel=0.02, notions=["Équation du radar"], figure=FIG_RADAR)

e.q("e5", r"""Une cible a une SER 16 fois plus petite qu'une autre. Quel est le rapport de leurs portées de détection par un même radar ?""",
    [r"La portée est divisée par 2", r"La portée est divisée par 16", r"La portée est divisée par 4", r"La portée est inchangée"],
    0, r"""$R_{max}\propto\sigma^{1/4}$ : $16^{1/4}=2$. Une réduction de SER de 12 dB ne divise la portée que par 2 : la furtivité doit viser des réductions de 20 à 30 dB pour être vraiment efficace.""",
    ["Équation du radar", "SER"])

e.num("e6", r"""Radar monopulse avec $d=10\lambda$. On mesure $|\Delta/\Sigma|=0{,}2$. Quel est l'écart angulaire de la cible ($|\Delta/\Sigma|\simeq\pi d\theta/\lambda$), en degrés ?""",
      0.365, r"""$\theta\simeq\dfrac{0{,}2}{\pi\times10}=6{,}37\cdot10^{-3}$ rad $\simeq0{,}36°$. Le signe de $\Delta$ (relativement à $\Sigma$) indique de quel côté se trouve la cible.
Avec un faisceau de 2,5° à $-3$ dB, cette mesure est bien plus fine que ce que permettrait la seule variation d'amplitude du lobe.""",
      unite="°", tol_rel=0.02, notions=["Monopulse"], figure=FIG_MONO, page=28)

e.num("e7", r"""Même radar monopulse ($d=10\lambda$). Au-delà de quel écart $|\theta|\approx\lambda/(2d)$ la mesure devient-elle ambiguë ? Réponse en degrés.""",
      2.86, r"""$\lambda/(2d)=1/20=0{,}05$ rad $\simeq2{,}86°$. Là, $\frac{\pi d}{\lambda}\sin\theta\approx\pi/2$ et la tangente diverge puis change de branche.
Un $d$ plus grand donne une pente plus forte (meilleure précision) mais une plage non ambiguë plus étroite.""",
      unite="°", tol_rel=0.02, notions=["Monopulse"], page=29)

e.num("e8", r"""Un radar a une ouverture uniforme de 1 m à 10 GHz (HPBW $=50{,}8°\lambda/W$). Quelle largeur de zone éclaire-t-il à $-3$ dB à 5 km ? Réponse en m.""",
      133, r"""HPBW $=50{,}8°\times0{,}03/1=1{,}52°=0{,}0266$ rad. À 5 km : $5000\times0{,}0266\simeq133$ m.
Sans monopulse, la position angulaire d'une cible n'est connue qu'à une fraction de cette largeur.""",
      unite="m", tol_rel=0.02, notions=["Monopulse", "Ouverture"], page=29)

e.num("e9", r"""Un écho radar revient 100 µs après l'émission. À quelle distance est la cible, en km ?""",
      15, r"""Aller-retour à la vitesse de la lumière : $R=\dfrac{c\tau}{2}=\dfrac{3\cdot10^8\times10^{-4}}{2}=15$ km.
La fréquence de répétition des impulsions doit laisser le temps à l'écho le plus lointain de revenir : 100 µs pour 15 km, soit au plus 10 kHz.""",
      unite="km", tol_rel=0.01, notions=["Équation du radar"])

e.q("e10", r"""On double la fréquence d'un radar en gardant la **même antenne** (même surface) et la même puissance. Comment évolue la puissance reçue d'une petite sphère ($\sigma=\pi a^2$ constant) ? On utilise $P_o=P_i\dfrac{A_e^2\sigma}{4\pi R^4\lambda^2}$.""",
    [r"Elle est multipliée par 4 (+6 dB), hors pertes atmosphériques", r"Elle est inchangée", r"Elle est divisée par 4", r"Elle est multipliée par 16"],
    0, r"""À aire effective fixée, $P_o\propto1/\lambda^2$ : $\lambda$ divisée par 2, donc $\times4$. (Le gain est $\times4$ mais il apparaît au carré, et $\lambda^2$ au numérateur divise par 4 : $16/4=4$.)
Pour une plaque, $\sigma\propto1/\lambda^2$ aussi : $\times16$ au total. La montée en fréquence est limitée par l'atténuation de la pluie et des gaz.""",
    ["Équation du radar"])

e.num("e11", r"""Radar **bistatique** : $P_o=P_i\dfrac{G_tG_r\lambda^2\sigma}{(4\pi)^3R'^2R''^2}$. L'émetteur est à $R'=20$ km de la cible, le récepteur à $R''=5$ km. Par rapport à un radar monostatique placé à 10 km (mêmes gains, même $\sigma$), quel est le rapport des puissances reçues ?""",
      1, r"""Bistatique : $R'^2R''^2=(20\times5)^2=10^4$ km⁴. Monostatique à 10 km : $R^4=10^4$ km⁴. Le rapport vaut **1**.
C'est le produit des distances qui compte : un récepteur proche de la zone surveillée compense un émetteur lointain (et peut rester discret, puisqu'il n'émet pas).""",
      tol=0.01, notions=["Équation du radar"], page=28)
