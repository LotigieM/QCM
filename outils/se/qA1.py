from commun import Fichier

F = Fichier("SE_A1_Quadripoles_sources", "a1", "A1 — Quadripôles, impédances, sources commandées", page=2)

FIG_THEV = r"""
\begin{circuitikz}
\draw (0,0) to[sV,l=$E_g$] (0,2) to[R,l=$Z_g$] (2.2,2) to[short,-o] (2.6,2);
\draw (0,0) to[short,-o] (2.6,0);
\draw (2.6,2) to[open,v^=$V$] (2.6,0);
\node at (1.3,-0.5) {Thévenin};
\begin{scope}[xshift=5cm]
\draw (0,0) to[isource,l=$I_N$] (0,2) -- (1.4,2) to[short,-o] (2.4,2);
\draw (1.4,2) to[R,l=$Z_N$] (1.4,0);
\draw (0,0) to[short,-o] (2.4,0);
\node at (1.2,-0.5) {Norton};
\end{scope}
\end{circuitikz}
"""

FIG_CHAINE = r"""
\begin{circuitikz}
\draw (0,0) to[sV,l=$E_g$] (0,2) to[R,l=$R_g$] (2,2) to[short,-o] (2.4,2);
\draw (0,0) to[short,-o] (2.4,0);
\draw[->,>={Stealth}] (2.4,0.3) -- node[left]{$V_e$} (2.4,1.7);
\draw[dashed] (2.75,-0.4) rectangle (6.55,2.5);
\draw (2.4,2) -- (3.4,2) to[R,l_=$R_e$] (3.4,0) -- (2.4,0);
\draw (4.8,2) to[cV,l=$A_vV_e$] (4.8,0);
\draw (4.8,2) to[R,l=$R_s$] (6.55,2) to[short,-o] (6.9,2);
\draw (4.8,0) -- (6.55,0) to[short,-o] (6.9,0);
\draw (6.9,2) -- (7.8,2) to[R,l=$R_L$] (7.8,0) -- (6.9,0);
\draw[->,>={Stealth}] (8.6,0.3) -- node[right]{$V_s$} (8.6,1.7);
\node at (4.65,-0.75) {amplificateur};
\end{circuitikz}
"""

FIG_TIA = r"""
\begin{circuitikz}
\draw (0,0) node[ground]{} to[isource,l=$i$] (0,2) -- (1.6,2) coordinate(m);
\draw (3,1.5) node[op amp](A){};
\draw (m) |- (A.-); \draw (A.+) -| ++(-0.4,-0.6) node[ground]{};
\draw (m) -- ++(0,0.9) coordinate(t1) to[R,l=$R_f$] (t1 -| A.out) coordinate(t2);
\draw (t1) -- ++(0,0.9) to[C,l=$C_f$] ($(t2)+(0,0.9)$) -- (t2);
\draw (t2) |- (A.out); \draw (A.out) to[short,-o] ++(0.5,0) node[right]{$v_s$};
\end{circuitikz}
"""

FIG_CAPTEUR = r"""
\begin{circuitikz}
\draw (0,0) node[ground]{} to[isource,l=$I_p$] (0,2) -- (1.4,2) to[C,l=$C$,*-] (1.4,0) node[ground]{};
\draw (1.4,2) -- (2.6,2) coordinate(m);
\draw (3.6,1.5) node[op amp](A){};
\draw (m) |- (A.-); \draw (A.+) -| ++(-0.4,-0.6) node[ground]{};
\draw (m) -- ++(0,1.1) coordinate(t) to[R,l=$R$] (t -| A.out) -- (A.out);
\draw (A.out) to[short,-o] ++(0.5,0) node[right]{$V_{\mathrm{out}}$};
\node at (2.2,-0.9) {(a)};
\begin{scope}[xshift=7.4cm]
\draw (0,0) node[ground]{} to[isource,l=$I_p$] (0,2) -- (1.2,2) to[C,l=$C$,*-] (1.2,0) node[ground]{};
\draw (1.2,2) -- (2.4,2) to[R,l=$R$,*-] (2.4,0) node[ground]{};
\draw (4.1,1.6) node[op amp,noinv input up](B){};
\draw (2.4,2) |- (B.+);
\draw (B.-) -- ++(-0.3,0) -- ++(0,-0.9) -| (B.out);
\draw (B.out) to[short,-o] ++(0.5,0) node[right]{$V_{\mathrm{out}}$};
\node at (2.2,-0.9) {(b)};
\end{scope}
\end{circuitikz}
"""

FIG_INV_ZG = r"""
\begin{circuitikz}
\draw (0,0) node[op amp](A){};
\draw (A.-) -- ++(-0.4,0) coordinate(n) to[R,l_=$R_1$] ++(-1.8,0) to[R,l_=$R_g$] ++(-1.8,0) coordinate(g);
\draw (g) to[sV,l_=$E_g$] ++(0,-2) node[ground]{};
\draw (n) -- ++(0,1) coordinate(t) to[R,l=$R_2$] (t -| A.out) -- (A.out);
\draw (A.+) -- ++(-0.4,0) node[ground]{};
\draw (A.out) to[short,-o] ++(0.4,0) node[right]{$v_s$};
\end{circuitikz}
"""

c = F.chapitre("cours", "Questions de cours")

c.q("c1", r"""Un générateur de Thévenin $(E_g, Z_g)$ est remplacé par un générateur de Norton équivalent $(I_N, Z_N)$. Que valent $I_N$ et $Z_N$ ?""",
    [r"$I_N=E_g/Z_g$ et $Z_N=Z_g$ en parallèle", r"$I_N=E_g/Z_g$ et $Z_N=Z_g$ en série",
     r"$I_N=E_g\,Z_g$ et $Z_N=1/Z_g$ en parallèle", r"$I_N=E_g/Z_g$ et $Z_N=0$"],
    0, r"""Les deux modèles doivent donner la même tension à vide et le même courant de court-circuit.
**À vide** : Thévenin donne $E_g$ ; Norton donne $Z_N I_N$. **En court-circuit** : Thévenin donne $E_g/Z_g$ ; Norton donne $I_N$ (tout le courant passe dans le court-circuit).
Donc $I_N=E_g/Z_g$ et $Z_N I_N=E_g \Rightarrow Z_N=Z_g$, placée **en parallèle** sur la source de courant (sinon une source de courant idéale en série imposerait le courant quelle que soit la résistance).""",
    ["Thévenin-Norton"], figure=FIG_THEV)

c.q("c2", r"""Un capteur a une impédance interne $Z_g$ **très grande** devant l'impédance d'entrée de l'étage qu'il attaque. Quel modèle de générateur est le plus naturel, et quelle grandeur faut-il lire ?""",
    [r"Norton : le capteur est proche d'une source de courant, il faut lire son courant (étage d'entrée à impédance d'entrée nulle)",
     r"Thévenin : le capteur est proche d'une source de tension, il faut lire sa tension (étage à impédance d'entrée infinie)",
     r"Les deux modèles sont faux quand $Z_g$ est grande",
     r"Norton, mais il faut lire la tension à ses bornes avec un étage à impédance d'entrée infinie"],
    0, r"""Quand $Z_g$ est grande, le courant fourni dépend peu de la charge : le capteur se comporte comme une **source de courant** (Norton). Pour récupérer tout ce courant, l'étage suivant doit avoir une **impédance d'entrée nulle** (diviseur de courant $\frac{I_e}{I_N}=\frac{Z_g}{Z_g+Z_e}\to1$ quand $Z_e\to0$) : c'est le rôle d'un amplificateur à transimpédance (masse virtuelle).
Inversement, si $Z_g$ est petite, on a une quasi-source de tension (Thévenin) qu'on lit avec $Z_e$ infinie.""",
    ["Thévenin-Norton", "Impédance d'entrée"])

c.q("c3", r"""Pour un amplificateur de tension idéal (VCVS, $V_s=A_vV_e$), quelles impédances d'entrée $Z_e$ et de sortie $Z_s$ faut-il ?""",
    [r"$Z_e=\infty$, $Z_s=0$", r"$Z_e=0$, $Z_s=0$", r"$Z_e=\infty$, $Z_s=\infty$", r"$Z_e=0$, $Z_s=\infty$"],
    0, r"""**Entrée en tension** : on veut lire la tension du générateur sans en prélever de courant, pour éviter le pont diviseur $\frac{Z_e}{Z_e+Z_g}$ : $Z_e=\infty$.
**Sortie en tension** : la tension de sortie ne doit pas dépendre de la charge, pour éviter le pont diviseur $\frac{Z_L}{Z_L+Z_s}$ : $Z_s=0$.
Règle générale du cours : entrée en tension $\Rightarrow Z_e=\infty$, entrée en courant $\Rightarrow Z_e=0$, sortie en tension $\Rightarrow Z_s=0$, sortie en courant $\Rightarrow Z_s=\infty$.""",
    ["Sources commandées"])

c.q("c4", r"""Quelle source commandée idéale a **$Z_e=0$ et $Z_s=\infty$** ?""",
    [r"CCCS : $I_s=A_iI_e$ (amplificateur de courant)", r"VCCS : $I_s=G_mV_e$ (transconductance)",
     r"CCVS : $V_s=R_mI_e$ (transrésistance)", r"VCVS : $V_s=A_vV_e$ (gain en tension)"],
    0, r"""$Z_e=0$ signifie que l'entrée est **en courant** (on absorbe tout le courant sans tension à ses bornes) ; $Z_s=\infty$ signifie que la sortie est **en courant** (le courant imposé ne dépend pas de la charge). Entrée courant + sortie courant : c'est la CCCS, de gain $A_i$ sans dimension.
VCCS : $Z_e=\infty$, $Z_s=\infty$. CCVS : $Z_e=0$, $Z_s=0$. VCVS : $Z_e=\infty$, $Z_s=0$.""",
    ["Sources commandées"])

c.q("c5", r"""On caractérise un capteur photodiode par un amplificateur à transimpédance $V_s=R_mI_e$. Quelle est l'unité de $R_m$, et quelles sont les impédances idéales de ce montage ?""",
    [r"Ohms ; $Z_e=0$ et $Z_s=0$", r"Siemens ; $Z_e=\infty$ et $Z_s=\infty$",
     r"Sans unité ; $Z_e=0$ et $Z_s=\infty$", r"Ohms ; $Z_e=\infty$ et $Z_s=0$"],
    0, r"""$R_m=V_s/I_e$ est le rapport d'une tension sur un courant : des **ohms** (V/A). C'est une CCVS : entrée **en courant** ($Z_e=0$, on récupère tout le courant de la photodiode) et sortie **en tension** ($Z_s=0$). La transconductance $G_m$ (VCCS) est, elle, en siemens.""",
    ["Sources commandées"])

c.q("c6", r"""Pour calculer l'impédance de **sortie** $Z_s$ d'un montage, que fait-on des sources **indépendantes** (générateurs d'entrée) ?""",
    [r"Une source de tension éteinte devient un court-circuit", r"Une source de courant éteinte devient un circuit ouvert",
     r"Une source de tension éteinte devient un circuit ouvert", r"Les sources commandées sont éteintes elles aussi"],
    [0, 1], r"""$Z_s=\frac{V_s}{I_s}\big|_{E_g=0}$ : on éteint les sources **indépendantes** ($E=0$ : fil, $I=0$ : interrupteur ouvert), on impose $V_s$ en sortie et on calcule le courant $I_s$ qui entre.
Les sources **commandées** ne sont jamais éteintes : leur valeur dépend d'une grandeur du circuit, qui peut rester non nulle (c'est ce qui donne par exemple $Z_s=0$ à un AOP contre-réactionné).""",
    ["Impédance de sortie"], multiple=True)

c.q("c7", r"""Un quadripôle est dit **unidirectionnel** quand $Z_{12}=0$ dans $\begin{pmatrix}V_e\\V_s\end{pmatrix}=\begin{pmatrix}Z_{11}&Z_{12}\\Z_{21}&Z_{22}\end{pmatrix}\begin{pmatrix}I_e\\I_s\end{pmatrix}$. Quelle conséquence pratique ?""",
    [r"Son impédance d'entrée vaut $Z_{11}$ quelle que soit la charge", r"Son impédance d'entrée dépend de la charge",
     r"Son gain est nul", r"Son impédance de sortie est nulle"],
    0, r"""Avec $Z_{12}=0$ : $V_e=Z_{11}I_e$, donc $Z_e=Z_{11}$ **indépendamment de ce qui est branché en sortie** (la sortie n'influence pas l'entrée). De même, $Z_s=Z_{22}$ ne dépend pas du générateur.
C'est ce qui permet de dimensionner une chaîne étage par étage. Si $Z_{12}\neq0$, il faut connaître la charge pour calculer $Z_e$ (piège classique du cours).""",
    ["Quadripôles"])

c.q("c8", r"""Un amplificateur à transconductance (VCCS, $I_s=G_mV_e$, impédance d'entrée $Z_e$) est attaqué par un générateur $(E_g,Z_g)$. Quel est le **gain composite** $G_{mc}=I_s/E_g$ (sortie en court-circuit) ?""",
    [r"$G_m\dfrac{Z_e}{Z_e+Z_g}$", r"$G_m\dfrac{Z_g}{Z_e+Z_g}$", r"$G_m$", r"$G_m\dfrac{Z_e+Z_g}{Z_e}$"],
    0, r"""L'entrée de l'amplificateur et le générateur forment un **pont diviseur de tension** : $V_e=\frac{Z_e}{Z_e+Z_g}E_g$. Donc $I_s=G_mV_e=G_m\frac{Z_e}{Z_e+Z_g}E_g$.
On retrouve $G_{mc}\to G_m$ quand $Z_e\to\infty$ : c'est pourquoi une entrée en tension doit avoir une grande impédance d'entrée. « Gain composite » = gain réel qui tient compte du générateur.""",
    ["Sources commandées", "Impédance d'entrée"])

c.q("c9", r"""Dans quel cas utilise-t-on la matrice **hybride** $H$ d'un quadripôle ?""",
    [r"Elle exprime $(V_e, I_s)$ en fonction de $(I_e, V_s)$ ; on l'utilise surtout pour les transistors",
     r"Elle exprime $(V_e, V_s)$ en fonction de $(I_e, I_s)$ ; c'est l'inverse de $Y$",
     r"Elle exprime $(I_e, I_s)$ en fonction de $(V_e, V_s)$",
     r"Elle n'existe que pour les quadripôles passifs"],
    0, r"""Trois représentations : $Z$ (tensions en fonction des courants), $Y=Z^{-1}$ (courants en fonction des tensions) et $H$, **hybride**, qui mélange : $(V_e,I_s)=H\,(I_e,V_s)$. Elle est naturelle pour le transistor bipolaire (entrée commandée en courant, $h_{21}=\beta$). La définition de la question 2 est celle de $Z$, pas de $H$.""",
    ["Quadripôles"])

c.q("c10", r"""Que valent les impédances d'entrée d'un montage **inverseur** (résistance d'entrée $R_1$, contre-réaction $R_2$) et d'un montage **non inverseur**, avec un AOP idéal ?""",
    [r"Inverseur : $R_1$ ; non inverseur : $\infty$", r"Inverseur : $R_1+R_2$ ; non inverseur : $R_1$",
     r"Inverseur : $\infty$ ; non inverseur : $R_1$", r"Les deux valent $R_1$"],
    0, r"""**Inverseur** : $R_1$ arrive sur la **masse virtuelle** ($V^-=0$), donc $I_e=V_e/R_1$ et $Z_e=R_1$. C'est souvent faible (k$\Omega$), un défaut du montage.
**Non inverseur** : l'entrée arrive directement sur la borne $+$, qui ne consomme aucun courant ($i^+=0$) : $Z_e=\infty$.
Dans les deux cas $Z_s=0$ (sortie d'un AOP idéal).""",
    ["Impédance d'entrée", "AOP"])

c.q("c11", r"""Pourquoi dit-on que le « gain » d'un étage réel est inférieur à son gain idéal $A_v$ ?""",
    [r"À cause du pont diviseur d'entrée $Z_e/(Z_e+Z_g)$", r"À cause du pont diviseur de sortie $Z_L/(Z_L+Z_s)$",
     r"Parce que l'AOP idéal a un gain fini", r"Parce que $Z_e$ est toujours nulle"],
    [0, 1], r"""Le gain réel $V_s/E_g$ d'un VCVS inséré dans une chaîne vaut
$$\frac{V_s}{E_g}=\frac{Z_e}{Z_e+Z_g}\,A_v\,\frac{Z_L}{Z_L+Z_s}$$
On perd du signal **à l'entrée** (si $Z_e$ n'est pas $\gg Z_g$) et **à la sortie** (si $Z_s$ n'est pas $\ll Z_L$). L'AOP idéal, lui, a un gain infini, ce n'est pas la raison.""",
    ["Quadripôles", "Impédance d'entrée"], multiple=True)

e = F.chapitre("exos", "Exercices", page=3)

e.num("e1", r"""Un capteur de f.é.m. $E_g=2\ \mathrm{V}$ et d'impédance interne $Z_g=1\ \mathrm{k\Omega}$ attaque un amplificateur d'impédance d'entrée $Z_e=10\ \mathrm{k\Omega}$. Quelle tension $V_e$ (en V) arrive réellement à l'entrée de l'amplificateur ?""",
      1.818, r"""Pont diviseur : $V_e=E_g\dfrac{Z_e}{Z_e+Z_g}=2\times\dfrac{10}{11}\approx1{,}82\ \mathrm{V}$.
On perd 9 % du signal avant même d'amplifier : il faudrait $Z_e\gg Z_g$ (par exemple un suiveur ou un non inverseur en tête).""",
      unite="V", tol_rel=0.01, notions=["Impédance d'entrée"])

e.num("e2", r"""Dans la chaîne ci-dessous : $E_g=100\ \mathrm{mV}$, $R_g=600\ \Omega$, amplificateur de tension $R_e=2{,}4\ \mathrm{k\Omega}$, $A_v=50$, $R_s=100\ \Omega$, charge $R_L=400\ \Omega$. Que vaut $V_s$ (en V) ?""",
      3.2, r"""Deux ponts diviseurs encadrent le gain idéal :
$$V_e=E_g\frac{R_e}{R_e+R_g}=0{,}1\times\frac{2400}{3000}=80\ \mathrm{mV}$$
$$V_s=A_vV_e\frac{R_L}{R_L+R_s}=50\times0{,}08\times\frac{400}{500}=3{,}2\ \mathrm{V}$$
Le gain global n'est que de 32 au lieu de 50 : on a perdu 20 % à l'entrée et 20 % à la sortie.""",
      unite="V", tol_rel=0.01, notions=["Quadripôles", "Impédance d'entrée", "Impédance de sortie"], figure=FIG_CHAINE)

e.num("e3", r"""Une source de courant $I_g=1\ \mathrm{mA}$ avec une résistance interne $Z_g=9\ \mathrm{k\Omega}$ **en parallèle** (modèle de Norton) attaque un amplificateur à entrée en courant d'impédance d'entrée $Z_e=1\ \mathrm{k\Omega}$. Quel courant $I_e$ (en mA) entre dans l'amplificateur ?""",
      0.9, r"""Diviseur de courant : le courant se partage entre $Z_g$ et $Z_e$ en raison inverse des impédances :
$$I_e=I_g\frac{Z_g}{Z_g+Z_e}=1\times\frac{9}{10}=0{,}9\ \mathrm{mA}$$
Pour récupérer tout le courant il faut $Z_e\ll Z_g$, idéalement $Z_e=0$ (masse virtuelle d'un transimpédance).""",
      unite="mA", tol_rel=0.01, notions=["Thévenin-Norton", "Impédance d'entrée"])

e.q("e4", r"""Un générateur de Thévenin a $E=12\ \mathrm{V}$ et $R=4\ \mathrm{k\Omega}$. Quel est son équivalent de Norton ?""",
    [r"$I_N=3\ \mathrm{mA}$ avec $4\ \mathrm{k\Omega}$ en parallèle", r"$I_N=3\ \mathrm{mA}$ avec $4\ \mathrm{k\Omega}$ en série",
     r"$I_N=48\ \mathrm{mA}$ avec $4\ \mathrm{k\Omega}$ en parallèle", r"$I_N=3\ \mathrm{mA}$ avec $250\ \Omega$ en parallèle"],
    0, r"""Courant de court-circuit : $I_N=E/R=12/4000=3\ \mathrm{mA}$ ; même résistance, **en parallèle**. Vérification à vide : $3\ \mathrm{mA}\times4\ \mathrm{k\Omega}=12\ \mathrm{V}$.""",
    ["Thévenin-Norton"])

e.num("e5", r"""On mesure la tension de sortie d'un étage : $5{,}0\ \mathrm{V}$ à vide, puis $4{,}0\ \mathrm{V}$ quand on le charge par $R_L=1\ \mathrm{k\Omega}$. En modélisant la sortie par un générateur de Thévenin, que vaut son impédance de sortie $Z_s$ (en $\Omega$) ?""",
      250, r"""À vide, on lit directement la f.é.m. : $E=5\ \mathrm{V}$. En charge : $4=5\,\dfrac{R_L}{R_L+Z_s}\Rightarrow R_L+Z_s=\dfrac{5}{4}R_L\Rightarrow Z_s=\dfrac{R_L}{4}=250\ \Omega$.
C'est la méthode expérimentale classique (« méthode de la demi-tension » si l'on cherche $R_L$ donnant $E/2$, alors $Z_s=R_L$).""",
      unite="Ω", tol_rel=0.01, notions=["Impédance de sortie", "Thévenin-Norton"])

e.num("e6", r"""Un générateur $(E_g, R_g=1\ \mathrm{k\Omega})$ attaque un montage inverseur à AOP idéal avec $R_1=9\ \mathrm{k\Omega}$ et $R_2=100\ \mathrm{k\Omega}$ (schéma). Que vaut le gain composite $v_s/E_g$ ?""",
      -10, r"""L'entrée de l'inverseur est une **masse virtuelle** : le générateur voit $R_g+R_1$ en série jusqu'à 0 V, d'où $i=\dfrac{E_g}{R_g+R_1}$, qui traverse $R_2$ : $v_s=-R_2\,i$.
$$\frac{v_s}{E_g}=-\frac{R_2}{R_g+R_1}=-\frac{100}{10}=-10$$
Le gain « annoncé » $-R_2/R_1\approx-11{,}1$ n'est atteint qu'avec $R_g=0$ : l'impédance d'entrée $R_1$ de l'inverseur n'est pas infinie.""",
      tol=0.05, notions=["Impédance d'entrée", "AOP"], figure=FIG_INV_ZG)

e.num("e7", r"""Deux étages en cascade : étage 1, $A_{v1}=10$, $Z_{e1}=1\ \mathrm{M\Omega}$, $Z_{s1}=1\ \mathrm{k\Omega}$ ; étage 2, $A_{v2}=5$, $Z_{e2}=9\ \mathrm{k\Omega}$, $Z_{s2}=0$. Le générateur d'entrée a une impédance négligeable devant $1\ \mathrm{M\Omega}$. Gain total $V_s/V_e$ ?""",
      45, r"""Le seul pont diviseur non négligeable est entre la sortie de l'étage 1 et l'entrée de l'étage 2 :
$$\frac{V_s}{V_e}=A_{v1}\,\frac{Z_{e2}}{Z_{e2}+Z_{s1}}\,A_{v2}=10\times\frac{9}{10}\times5=45$$
On ne peut pas multiplier les gains « à vide » sans tenir compte des impédances : c'est l'intérêt d'avoir $Z_s\ll Z_e$ de l'étage suivant.""",
      tol=0.3, notions=["Quadripôles"])

e.num("e8", r"""Amplificateur à transimpédance (schéma) : AOP idéal, le courant $i$ du microphone entre sur la borne $-$. On veut une transimpédance de $10\,000\ \mathrm{V/A}$ en basse fréquence et on prend $C_f=1{,}6\ \mathrm{nF}$. Quelle est la fréquence de coupure à $-3$ dB (en kHz) ?""",
      9.95, r"""Masse virtuelle : tout $i$ traverse $Z_f=R_f\parallel\frac{1}{C_fp}$, donc
$$\frac{v_s}{i}=-\frac{R_f}{1+R_fC_fp}$$
En basse fréquence $|v_s/i|=R_f=10\ \mathrm{k\Omega}$. Coupure : $f_c=\dfrac{1}{2\pi R_fC_f}=\dfrac{1}{2\pi\times10^4\times1{,}6\cdot10^{-9}}\approx9{,}95\ \mathrm{kHz}$.
$C_f$ limite la bande (et stabilise le montage en pratique).""",
      unite="kHz", tol_rel=0.02, notions=["Sources commandées", "Transimpédance"], figure=FIG_TIA)

e.q("e9", r"""Un capteur est une source de courant $I_p$ en parallèle avec une capacité parasite $C$. On compare les deux montages (AOP idéaux). Lequel a une réponse **indépendante de $C$**, et que vaut sa sortie ?""",
    [r"(a) : $V_{\mathrm{out}}=-RI_p$, car $C$ est entre deux points à 0 V et ne prend aucun courant",
     r"(b) : $V_{\mathrm{out}}=RI_p$, le suiveur isole $C$",
     r"(a) : $V_{\mathrm{out}}=-\dfrac{RI_p}{1+jRC\omega}$",
     r"Aucun : $C$ limite toujours la bande passante"],
    0, r"""**(a)** : l'entrée $-$ est une masse virtuelle, donc $C$ a 0 V à ses bornes et n'absorbe aucun courant ; tout $I_p$ traverse $R$ : $V_{\mathrm{out}}=-RI_p$. C'est un CCVS d'impédance d'entrée nulle, sa bande n'est pas limitée par $C$.
**(b)** : $I_p$ se répartit entre $R$ et $C$, $V^+=\dfrac{R}{1+jRC\omega}I_p$, recopiée par le suiveur : **passe-bas** de coupure $\frac{1}{2\pi RC}$. Le suiveur isole la charge, mais pas la capacité du capteur.
Conclusion : pour un capteur en courant, entrée en courant ($Z_e=0$).""",
    ["Transimpédance", "Impédance d'entrée"], figure=FIG_CAPTEUR)

e.q("e10", r"""Un ampli de tension a $Z_e=50\ \mathrm{k\Omega}$ et $Z_s=200\ \Omega$. On peut choisir l'un des deux branchements pour un capteur $(E_g, Z_g=5\ \mathrm{k\Omega})$ et une charge $R_L=800\ \Omega$ : (1) brancher directement ; (2) insérer un suiveur idéal entre le capteur et l'ampli. Quel est le gain $V_s/E_g$ dans chaque cas, pour $A_v=20$ ?""",
    [r"(1) $\approx14{,}5$ ; (2) $16$", r"(1) $20$ ; (2) $20$", r"(1) $\approx18{,}2$ ; (2) $20$", r"(1) $16$ ; (2) $\approx14{,}5$"],
    0, r"""(1) $\dfrac{V_s}{E_g}=\dfrac{50}{55}\times20\times\dfrac{800}{1000}=0{,}909\times16\approx14{,}5$.
(2) Le suiveur idéal ($Z_e=\infty$, $Z_s=0$) supprime le pont d'entrée, mais **pas** celui de sortie : $20\times0{,}8=16$.
Un adaptateur d'impédance ne règle que le pont devant lequel on le place.""",
    ["Quadripôles", "Impédance de sortie"])
