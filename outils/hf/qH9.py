from commun import Fichier

F = Fichier("HF_H9_Interfaces_milieux_GPR", "h9", "H9 — Ondes dans la matière, interfaces et radar de sol", page=23)

FIG_INTERFACE = r"""
\begin{tikzpicture}[scale=0.95]
\fill[black!10] (-3.5,-2.2) rectangle (3.5,0);
\draw[thick] (-3.5,0) -- (3.5,0);
\draw[densely dashed,black!50] (0,-2.2) -- (0,2.2);
\node[font=\small] at (-2.5,0.3) {milieu 1 ($\varepsilon_{r1}$)};
\node[font=\small] at (-2.5,-0.3) {milieu 2 ($\varepsilon_{r2}$)};
\draw[->,very thick] (130:2.6) -- (0,0); \draw[->,very thick] (0,0) -- (50:2.6); \draw[->,very thick] (0,0) -- (-70:2.3);
\draw (0,0.9) arc[start angle=90,end angle=130,radius=0.9]; \node[font=\small] at (110:1.2) {$\vartheta_i$};
\draw (0,0.9) arc[start angle=90,end angle=50,radius=0.9]; \node[font=\small] at (70:1.2) {$\vartheta_i$};
\draw (0,-0.9) arc[start angle=-90,end angle=-70,radius=0.9]; \node[font=\small] at (-80:1.2) {$\vartheta_t$};
\node[font=\small] at (130:2.95) {incidente}; \node[font=\small] at (50:2.9) {réfléchie}; \node[font=\small] at (-70:2.6) {transmise};
\end{tikzpicture}
"""

FIG_BREWSTER = r"""
\begin{tikzpicture}
\begin{axis}[width=9.5cm,height=5cm,xlabel={$\vartheta_i$ ($^\circ$)},ylabel={$|\Gamma|$},xmin=0,xmax=90,ymin=0,ymax=1,xtick={0,15,30,45,60,75,90},grid=major,grid style={black!15}]
\addplot[domain=0:89.9,samples=200,very thick] {abs((cos(x)-sqrt(4-sin(x)^2))/(cos(x)+sqrt(4-sin(x)^2)))};
\addplot[domain=0:89.9,samples=300,very thick,densely dashed] {abs((4*cos(x)-sqrt(4-sin(x)^2))/(4*cos(x)+sqrt(4-sin(x)^2)))};
\node[font=\footnotesize,fill=white,inner sep=1pt] at (axis cs:25,0.62) {(a) trait plein};
\node[font=\footnotesize,fill=white,inner sep=1pt] at (axis cs:25,0.48) {(b) tirets};
\end{axis}
\end{tikzpicture}
"""

FIG_GPR = r"""
\begin{tikzpicture}[scale=0.9]
\fill[black!12] (0,-2.4) rectangle (6,0); \draw[thick] (0,0) -- (6,0);
\node[font=\small] at (1.1,-2.1) {sol $\varepsilon_r$};
\fill[black!70] (3,-1.6) circle (0.15); \node[font=\small,right] at (3.2,-1.6) {objet};
\foreach \x in {0.6,1.8,3,4.2,5.4} { \draw[thick,fill=white] (\x-0.2,0) rectangle (\x+0.2,0.3); \draw[thin,->] (\x,0) -- (3,-1.45); }
\draw[cote] (6.3,0) -- node[right]{$d$} (6.3,-1.6);
\draw[cote] (3,0.55) -- node[above]{$\Delta$} (4.2,0.55);
\begin{scope}[xshift=8.4cm,yshift=-2.6cm]
\begin{axis}[width=5.6cm,height=4.6cm,xlabel={position $\Delta$ (m)},ylabel={retard $\tau$ (ns)},y dir=reverse,xmin=-2,xmax=2,ymin=0,ymax=50,grid=major,grid style={black!15}]
\addplot[domain=-2:2,samples=100,very thick] {2*sqrt(x^2+1)/0.1};
\end{axis}
\end{scope}
\end{tikzpicture}
"""

FIG_COUCHE = r"""
\begin{tikzpicture}
\fill[black!6] (0,0) rectangle (2.5,2); \fill[black!18] (2.5,0) rectangle (3.4,2); \fill[black!35] (3.4,0) rectangle (6,2);
\node[align=center,font=\small] at (1.25,1) {air\\$\zeta_0$};
\node[align=center,font=\small] at (2.95,1) {couche\\$\zeta_2$};
\node[align=center,font=\small] at (4.7,1) {matériau\\$\varepsilon_r=9$};
\draw[cote] (2.5,2.3) -- node[above]{$e$} (3.4,2.3);
\draw[->,thick] (0.3,0.3) -- (2.2,0.3);
\end{tikzpicture}
"""

c = F.chapitre("cours", "9.0 Questions de cours")

c.q("c1", r"""Une onde plane en incidence normale sur un empilement de milieux se traite comme une **ligne de transmission**. Quelle analogie est correcte ?""",
    [r"$E\leftrightarrow V$, $H\leftrightarrow I$, impédance d'onde $\zeta\leftrightarrow Z_c$, nombre d'onde $k\leftrightarrow$ constante de propagation",
     r"$E\leftrightarrow I$, $H\leftrightarrow V$, $\zeta\leftrightarrow1/Z_c$",
     r"$\varepsilon_r\leftrightarrow Z_c$",
     r"Aucune analogie n'est possible car l'onde n'est pas guidée"],
    0, r"""Les équations de Maxwell pour $E_x(z)$ et $H_y(z)$ ont exactement la forme des équations des télégraphistes. Toute la boîte à outils des lignes s'applique : $\Gamma=\frac{\zeta_2-\zeta_1}{\zeta_2+\zeta_1}$ à une interface, impédance ramenée à travers une couche, adaptation par couche quart d'onde (radômes, traitements antireflets), petites réflexions multiples.""",
    ["Onde plane dans un milieu", "Interfaces"])

c.q("c2", r"""Incidence normale d'un milieu 1 vers un milieu 2 (non magnétiques, sans pertes). Quelles affirmations sont vraies ?""",
    [r"$\zeta=\zeta_0/\sqrt{\varepsilon_r}$ et $\Gamma=\dfrac{\sqrt{\varepsilon_{r1}}-\sqrt{\varepsilon_{r2}}}{\sqrt{\varepsilon_{r1}}+\sqrt{\varepsilon_{r2}}}$",
     r"Vers un milieu plus dense ($\varepsilon_{r2}>\varepsilon_{r1}$), $\Gamma<0$", r"Le coefficient de transmission vaut $\tau=1+\Gamma$",
     r"Vers un milieu plus dense, $\Gamma>0$", r"$\Gamma$ dépend de l'épaisseur du milieu 2 même s'il est semi-infini"],
    [0, 1, 2], r"""$\Gamma=\frac{\zeta_2-\zeta_1}{\zeta_2+\zeta_1}$ avec $\zeta\propto1/\sqrt{\varepsilon_r}$ : en remplaçant, les $\zeta_0$ se simplifient. Un milieu plus dense a une impédance plus faible (comme une charge plus petite que $Z_c$) : $\Gamma<0$, l'écho change de signe.
Continuité du champ tangentiel : $E_t=E_i+E_r$, d'où $\tau=1+\Gamma$ (qui peut dépasser 1 pour $\Gamma>0$ sans violer la conservation de l'énergie : les impédances diffèrent).""",
    ["Interfaces"], multiple=True)

c.q("c3", r"""Que vaut approximativement le coefficient de réflexion sur un **bon conducteur**, et sur un milieu très **peu dense** vu depuis un milieu très dense ?""",
    [r"Conducteur : $\Gamma\simeq-1$ (mur électrique, PEC) ; milieu peu dense vu d'un milieu très dense : $\Gamma\simeq+1$ (mur magnétique, PMC)",
     r"Conducteur : $\Gamma\simeq+1$ ; milieu peu dense : $\Gamma\simeq-1$",
     r"$\Gamma\simeq0$ dans les deux cas",
     r"Conducteur : $\Gamma=0$ car il absorbe l'onde"],
    0, r"""Dans un conducteur, $\zeta=\sqrt{j\omega\mu/\sigma}$ est minuscule (quelques mΩ pour le cuivre) : comme un court-circuit, $\Gamma\simeq-1+(1+j)k_0\delta$.
Depuis l'eau ($\varepsilon_r=80$) vers l'air, $\zeta_2\gg\zeta_1$ : comme un circuit ouvert, $\Gamma\to+1$. Le métal réfléchit sans absorber (presque toute la puissance repart), c'est pourquoi il fait écran.""",
    ["Interfaces", "Effet de peau"])

c.q("c4", r"""Quelles affirmations sur la propagation dans un **bon conducteur** ($\sigma\gg\omega\varepsilon$) sont vraies ?""",
    [r"L'onde décroît sur l'épaisseur de peau $\delta=1/\sqrt{\pi f\mu\sigma}$", r"$\delta$ diminue quand la fréquence augmente",
     r"$k\simeq(1-j)/\delta$ : l'amplitude est divisée par $e$ à chaque $\delta$", r"$\delta$ augmente avec la conductivité", r"L'onde traverse un conducteur sans atténuation"],
    [0, 1, 2], r"""$\delta\propto1/\sqrt{f\sigma}$ : quelques micromètres pour le cuivre au GHz. Les courants HF circulent en surface : d'où l'argenture des guides, et l'efficacité des blindages minces.
Pour atténuer de $A$ dB par absorption, il faut une épaisseur $s=\frac{A}{8{,}686}\delta$ (40 dB : $4{,}6\delta$), et la réflexion ajoute encore de l'atténuation.""",
    ["Effet de peau"], multiple=True)

c.q("c5", r"""Incidence **oblique** sur une interface entre deux diélectriques (schéma). Quelles affirmations sont vraies ?""",
    [r"On décompose l'onde en polarisations TE (E perpendiculaire au plan d'incidence) et TM (H perpendiculaire)",
     r"Seule la polarisation TM présente un angle de Brewster ($\tan\vartheta_B=\sqrt{\varepsilon_{r2}/\varepsilon_{r1}}$) où $\Gamma=0$",
     r"En incidence rasante, $|\Gamma|\to1$ pour les deux polarisations",
     r"La loi de Snell s'écrit $\sqrt{\varepsilon_{r1}}\cos\vartheta_i=\sqrt{\varepsilon_{r2}}\cos\vartheta_t$",
     r"TE et TM ont toujours le même coefficient de réflexion"],
    [0, 1, 2], r"""Chaque polarisation voit une impédance d'onde différente : $\zeta^{TE}=\zeta/\cos\vartheta$, $\zeta^{TM}=\zeta\cos\vartheta$. En TM, elles deviennent égales des deux côtés à l'angle de Brewster ; en TE, jamais.
Snell : $k_1\sin\vartheta_i=k_2\sin\vartheta_t$ (continuité de la phase le long de l'interface), avec des **sinus**. En incidence normale, TE et TM coïncident ; ils se séparent nettement au-delà de 60° environ : l'interface polarise l'onde réfléchie (lunettes polarisantes).""",
    ["Incidence oblique", "Brewster"], figure=FIG_INTERFACE, multiple=True)

c.q("c6", r"""Le graphe donne $|\Gamma(\vartheta_i)|$ de l'air vers un diélectrique $\varepsilon_r=4$, pour les deux polarisations (a) et (b). Lequel est TM et à quel angle s'annule-t-il ?""",
    [r"(b) est TM, il s'annule à $\arctan2\simeq63{,}4°$", r"(a) est TM, il s'annule à 45°", r"(b) est TE, il s'annule à $63{,}4°$", r"Aucune courbe ne s'annule"],
    0, r"""En incidence normale, les deux valent $|\Gamma|=\frac{2-1}{2+1}=\frac13$. La courbe TE (a) croît de façon monotone jusqu'à 1 ; la courbe TM (b) s'annule à l'angle de Brewster $\tan\vartheta_B=\sqrt{4/1}=2$, soit $63{,}4°$, puis remonte vers 1 en incidence rasante.""",
    ["Brewster", "Incidence oblique"], figure=FIG_BREWSTER, melanger=False)

c.q("c7", r"""Un radar de sol (GPR) mesure un retard $\tau$ entre l'émission et un écho. Quelles affirmations sont vraies ?""",
    [r"La profondeur apparente vaut $d=v\tau/2$ avec $v=c/\sqrt{\varepsilon_r}$ **supposée**",
     r"La résolution en profondeur est d'environ $v/BW$ : plus de bande donne une meilleure résolution",
     r"Basse fréquence : pénétration plus profonde ; haute fréquence : meilleure résolution mais portée réduite",
     r"La profondeur se mesure directement, sans hypothèse sur le sol",
     r"La conductivité du sol ne joue aucun rôle"],
    [0, 1, 2], r"""Le radar ne mesure qu'un temps : la profondeur dépend de la vitesse qu'on **suppose** ($\varepsilon_r$ du sol). Si l'onde traverse une cavité d'air plus rapide, le fond apparaît trop haut.
La résolution est fixée par la durée de l'impulsion, donc par la bande. L'atténuation $\alpha\simeq\sigma\zeta_0/(2\sqrt{\varepsilon_r})$ croît avec $\sigma$, qui augmente avec la fréquence et l'humidité : compromis portée/résolution.""",
    ["Radar de sol"], multiple=True, page=24)

c.q("c8", r"""Plasma ionosphérique : $\varepsilon_r\simeq1-\omega_p^2/\omega^2$. Quelles affirmations sont vraies ?""",
    [r"Sous la fréquence plasma ($f<f_p$), $k$ est imaginaire : l'onde est réfléchie (ondes courtes réfléchies par l'ionosphère)",
     r"Au-dessus, l'onde traverse avec $v_\varphi v_g=c^2$, comme dans un guide d'ondes",
     r"Le retard supplémentaire (erreur GNSS) décroît en $1/f^2$",
     r"Les fréquences GHz sont réfléchies par l'ionosphère",
     r"Le retard ionosphérique ne dépend pas de la densité d'électrons"],
    [0, 1, 2], r"""$k^2=k_0^2-k_p^2$ : même relation de dispersion qu'un guide, avec $f_p$ (1 à 20 MHz) comme fréquence de coupure. En dessous, onde évanescente et réflexion (radio ondes courtes à longue distance) ; au-dessus, propagation dispersive.
Erreur de distance GNSS : $\Delta d\simeq0{,}403\,\text{TECU}/(f_{\text{GHz}}^2\cos\vartheta)$ m, proportionnelle au contenu total en électrons ; la mesure à deux fréquences permet de l'éliminer.""",
    ["Plasma"], multiple=True, page=24)

c.q("c9", r"""Pourquoi une couche d'impédance $\zeta_2=\sqrt{\zeta_1\zeta_3}$ et d'épaisseur $\lambda_2/4$ supprime-t-elle la réflexion entre deux milieux $\zeta_1$ et $\zeta_3$ (schéma) ?""",
    [r"C'est un transformateur quart d'onde : les réflexions sur les deux faces s'annulent par interférence",
     r"Parce qu'elle absorbe l'onde réfléchie",
     r"Parce qu'elle a la même impédance que le milieu 3",
     r"Parce que toute couche mince supprime la réflexion"],
    0, r"""Analogie ligne : la couche est un tronçon $\lambda/4$ d'impédance $\sqrt{\zeta_1\zeta_3}$, qui ramène $\zeta_3$ en $\zeta_2^2/\zeta_3=\zeta_1$. Comme pour le transformateur, la seconde réflexion revient avec un aller-retour de $\pi$ et compense la première.
Applications : traitements antireflets des lentilles, radômes, absorbants, et même lentilles diélectriques des antennes. Comme le transformateur, l'adaptation n'est parfaite qu'à une fréquence.""",
    ["Interfaces", "Transformateur λ/4"], figure=FIG_COUCHE)

e = F.chapitre("exos", "9.1 Exercices")

e.num("e1", r"""Une onde arrive en incidence normale de l'air sur un plastique $\varepsilon_r=2{,}25$. Quel pourcentage de la puissance est réfléchi ?""",
      4, r"""$\sqrt{\varepsilon_r}=1{,}5$ : $\Gamma=\dfrac{1-1{,}5}{1+1{,}5}=-0{,}2$, donc $|\Gamma|^2=4\,\%$.
Le signe négatif indique un écho inversé (milieu plus dense). Pour le verre ($\varepsilon_r=4$) on aurait 11 %.""",
      unite="%", tol=0.2, notions=["Interfaces"])

e.num("e2", r"""Une onde polarisée TM arrive de l'air sur un diélectrique $\varepsilon_r=3$. Sous quel angle d'incidence (angle de Brewster) n'y a-t-il aucune réflexion ? Réponse en degrés.""",
      60, r"""$\tan\vartheta_B=\sqrt{\varepsilon_{r2}/\varepsilon_{r1}}=\sqrt3\Rightarrow\vartheta_B=60°$.
Une onde de polarisation quelconque arrivant sous cet angle est réfléchie avec la seule composante TE : la réflexion est polarisée.""",
      unite="°", tol_rel=0.01, notions=["Brewster"], figure=FIG_INTERFACE)

e.num("e3", r"""Calculer l'épaisseur de peau du cuivre ($\sigma=5{,}8\cdot10^7$ S/m, $\mu=\mu_0=4\pi\cdot10^{-7}$ H/m) à 10 GHz, en µm.""",
      0.661, r"""$$\delta=\frac1{\sqrt{\pi f\mu\sigma}}=\frac{1}{\sqrt{\pi\times10^{10}\times4\pi\cdot10^{-7}\times5{,}8\cdot10^7}}\simeq6{,}6\cdot10^{-7}\ \text{m}=0{,}66\ \mu\text{m}.$$
Une rugosité de surface de l'ordre du micromètre augmente donc sensiblement les pertes des lignes à 10 GHz.""",
      unite="µm", tol_rel=0.02, notions=["Effet de peau"])

e.num("e4", r"""Quelle épaisseur de cuivre ($\delta=2{,}09$ µm à 1 GHz) atténue une onde de 60 dB **par absorption** ? Réponse en µm.""",
      14.4, r"""Amplitude en $e^{-s/\delta}$ ; 60 dB en amplitude $=10^{-3}$ : $s=\delta\ln1000=6{,}91\delta\simeq14{,}4$ µm.
(Ou : $60/8{,}686=6{,}91$ népers.) La réflexion à l'entrée ($\Gamma\simeq-1$) ajoute encore beaucoup d'atténuation : un blindage de quelques dizaines de micromètres suffit en HF, à condition de ne laisser **aucune fente** (une fente de $\lambda/2$ rayonne comme une antenne).""",
      unite="µm", tol_rel=0.02, notions=["Effet de peau"])

e.num("e5", r"""Un sol a $\varepsilon_r=4$ et $\sigma=0{,}01$ S/m (faibles pertes : $\alpha\simeq\sigma\zeta_0/(2\sqrt{\varepsilon_r})$, $\zeta_0=377\ \Omega$). Quelle est l'atténuation, en dB/m ?""",
      8.19, r"""$\alpha\simeq\dfrac{0{,}01\times377}{2\times2}=0{,}943$ Np/m, soit $8{,}686\times0{,}943\simeq8{,}2$ dB/m.
Pour un écho venant de 2 m de profondeur (4 m aller-retour) : 33 dB de pertes, en plus de l'étalement sphérique. Un sol humide et argileux limite fortement la portée d'un GPR.""",
      unite="dB/m", tol_rel=0.02, notions=["Onde plane dans un milieu", "Radar de sol"])

e.num("e6", r"""Un GPR détecte un écho à $\tau=30$ ns dans un sol supposé de permittivité $\varepsilon_r=4$. Quelle est la profondeur apparente, en m ?""",
      2.25, r"""$v=c/\sqrt{\varepsilon_r}=1{,}5\cdot10^8$ m/s $=0{,}15$ m/ns. Aller-retour : $d=v\tau/2=0{,}15\times30/2=2{,}25$ m.
Si le sol a en réalité $\varepsilon_r=9$, la vraie profondeur est 1,5 m : la précision dépend entièrement de la vitesse supposée.""",
      unite="m", tol_rel=0.01, notions=["Radar de sol"], figure=FIG_GPR, page=24)

e.num("e7", r"""Même sol ($\varepsilon_r=4$), GPR de bande $BW=500$ MHz. Quelle est la résolution en profondeur $\Delta d\simeq v/BW$, en m ?""",
      0.3, r"""$\Delta d\simeq\dfrac{1{,}5\cdot10^8}{5\cdot10^8}=0{,}3$ m. Deux réflecteurs plus proches que 30 cm se confondent.
Pour améliorer, il faut plus de bande, donc une fréquence centrale plus haute ($BW<2f_c$), au prix de la pénétration.""",
      unite="m", tol_rel=0.01, notions=["Radar de sol"], page=24)

e.q("e8", r"""Un GPR explore un sol $\varepsilon_r=16$. Pour un écho venant du sol vers l'objet, $\Gamma=\dfrac{\sqrt{\varepsilon_{sol}}-\sqrt{\varepsilon_{obj}}}{\sqrt{\varepsilon_{sol}}+\sqrt{\varepsilon_{obj}}}$. Quelles affirmations sont vraies ?""",
    [r"Une canalisation métallique donne $\Gamma\simeq-1$", r"Une cavité d'air donne $\Gamma=+0{,}6$, de polarité opposée au métal",
     r"Une roche de même permittivité que le sol est quasi invisible", r"Une cavité d'air donne le même signe d'écho que le métal", r"Tous les objets enterrés donnent le même écho"],
    [0, 1, 2], r"""- Métal : $\zeta\to0$, $\Gamma\simeq-1$.
- Air : $\Gamma=\frac{4-1}{4+1}=+0{,}6$ : écho fort et **inversé** par rapport au métal (c'est ce qui permet de distinguer une conduite pleine d'une conduite vide).
- Même $\varepsilon_r$ : $\Gamma\simeq0$, pas de contraste, pas d'écho.
C'est le **contraste** d'impédance qui rend un objet visible.""",
    ["Radar de sol", "Interfaces"], multiple=True, page=24)

e.num("e9", r"""B-scan d'un GPR (schéma) : un objet ponctuel est à $d=1$ m de profondeur, dans un sol où $v=0{,}1$ m/ns. Quel retard mesure-t-on quand l'antenne est décalée de $\Delta=1$ m latéralement ? Réponse en ns.""",
      28.3, r"""Trajet aller : $\sqrt{\Delta^2+d^2}=\sqrt2$ m. Aller-retour : $\tau=\dfrac{2\sqrt2}{0{,}1}\simeq28{,}3$ ns (contre 20 ns à la verticale).
En déplaçant l'antenne, on trace l'**hyperbole** $(v\tau/2)^2=\Delta^2+d^2$ : le sommet donne la position de l'objet, la courbure permet d'estimer $v$ (donc $\varepsilon_r$) sans hypothèse.""",
      unite="ns", tol_rel=0.01, notions=["Radar de sol"], figure=FIG_GPR, page=24)

e.num("e10", r"""On veut supprimer à 10 GHz la réflexion de l'air vers un matériau $\varepsilon_r=9$ par une couche quart d'onde (schéma). Quelle est son épaisseur $e$, en mm ?""",
      4.33, r"""Impédances : $\zeta_0$ et $\zeta_0/3$. Couche : $\zeta_2=\sqrt{\zeta_0\cdot\zeta_0/3}=\zeta_0/\sqrt3$, donc $\varepsilon_{r2}=3$.
Épaisseur : $\lambda_2/4=\dfrac{\lambda_0}{4\sqrt{\varepsilon_{r2}}}=\dfrac{30}{4\times1{,}732}\simeq4{,}33$ mm.
Sans couche, $|\Gamma|=0{,}5$ (25 % de puissance réfléchie).""",
      unite="mm", tol_rel=0.02, notions=["Interfaces", "Transformateur λ/4"], figure=FIG_COUCHE)

e.num("e11", r"""Erreur de distance GNSS due à l'ionosphère : $\Delta d\simeq\dfrac{0{,}403\,\text{TECU}}{f_{\text{GHz}}^2\cos\vartheta}$ m. Avec 50 TECU, un signal à 1,2 GHz et un satellite au zénith ($\vartheta=0$), que vaut $\Delta d$, en m ?""",
      14.0, r"""$\Delta d\simeq\dfrac{0{,}403\times50}{1{,}44\times1}\simeq14$ m.
L'erreur augmente vers l'horizon ($1/\cos\vartheta$) et diminue avec la fréquence ($1/f^2$). En mesurant deux fréquences (L1 et L5), on estime le TEC et on corrige.""",
      unite="m", tol_rel=0.02, notions=["Plasma"], page=24)

e.num("e12", r"""Calculer la fréquence plasma $f_p=\dfrac1{2\pi}\sqrt{\dfrac{n_ee^2}{m_e\varepsilon_0}}$ pour $n_e=10^{12}$ électrons/m³ ($e=1{,}6\cdot10^{-19}$ C, $m_e=9{,}11\cdot10^{-31}$ kg, $\varepsilon_0=8{,}85\cdot10^{-12}$ F/m). Réponse en MHz.""",
      8.98, r"""$\omega_p^2=\dfrac{10^{12}\times(1{,}6\cdot10^{-19})^2}{9{,}11\cdot10^{-31}\times8{,}85\cdot10^{-12}}=3{,}17\cdot10^{15}$, $\omega_p=5{,}63\cdot10^7$ rad/s, $f_p\simeq9$ MHz.
Une onde verticale à 5 MHz est réfléchie (radio ondes courtes), une onde à 100 MHz ou au GHz traverse. Formule pratique : $f_p\approx9\sqrt{n_e}$ Hz.""",
      unite="MHz", tol_rel=0.02, notions=["Plasma"], page=24)
