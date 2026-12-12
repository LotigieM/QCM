from commun import Fichier

F = Fichier("SE_A6_MOSFET", "a6", "A6 — Le transistor MOSFET", page=18)

FIG_SYMB = r"""
\begin{circuitikz}
\draw (0,0) node[nmos](N){};
\node[left] at (N.G) {G}; \node[right] at (N.D) {D}; \node[right] at (N.S) {S};
\node at (0.2,-1.3) {NMOS};
\draw (2.6,0) node[pmos](P){};
\node[left] at (P.G) {G}; \node[right] at (P.D) {D}; \node[right] at (P.S) {S};
\node at (2.8,-1.3) {PMOS};
\end{circuitikz}
"""
FIG_ECH = r"""
\begin{circuitikz}
\draw (0,0) node[op amp,noinv input up](A1){};
\draw (A1.+) to[short,-o] ++(-0.6,0) node[left]{$V_{\mathrm{in}}$};
\draw (A1.-) -- ++(-0.3,0) -- ++(0,-0.8) coordinate(f) -- (f -| A1.out) -- (A1.out);
\draw (A1.out) -- ++(0.6,0) coordinate(d);
\draw (d) -- ++(0.3,0) node[nmos,rotate=-90,anchor=S](M){};
\draw (M.G) -- ++(0,0.4) node[above]{$V_{\mathrm{clk}}$};
\draw (M.D) -- ++(0.5,0) coordinate(h);
\draw (h) to[C,l=$C_h$,*-] ++(0,-1.6) node[ground]{};
\draw ($(h)+(2.0,-0.5)$) node[op amp,noinv input up](A2){};
\draw (h) |- (A2.+);
\draw (A2.-) -- ++(-0.3,0) -- ++(0,-0.8) coordinate(f2) -- (f2 -| A2.out) -- (A2.out);
\draw (A2.out) to[short,-o] ++(0.5,0) node[right]{$V_{\mathrm{out}}$};
\end{circuitikz}
"""
FIG_MULT = r"""
\begin{circuitikz}
\draw (0,0) node[op amp,noinv input up](A){};
\draw (A.+) to[short,-o] ++(-0.8,0) node[left]{$V_1$};
\draw (A.-) -- ++(-0.4,0) coordinate(n) -- ++(0,-0.9) coordinate(g);
\draw (g) to[R,l_=$R$,*-] (g -| A.out) -- (A.out);
\draw (g) -- ++(0,-0.3) node[nmos,anchor=D](M){};
\draw (M.S) node[ground]{};
\draw (M.G) -- ++(-0.4,0) node[left]{$V_2$};
\draw (A.out) to[short,*-o] ++(0.5,0) node[right]{$V_s$};
\end{circuitikz}
"""
FIG_INVR = r"""
\begin{circuitikz}
\draw (0,0) node[nmos](M){};
\draw (M.S) node[ground]{};
\draw (M.G) -- ++(-0.6,0) node[left]{$V_{\mathrm{in}}$};
\draw (M.D) to[short,-*] ++(0,0.3) coordinate(o) to[R,l=$R_1$] ++(0,1.5) node[above]{$V_{DD}=5$ V};
\draw (o) -- ++(1.4,0) coordinate(c) to[short,-o] ++(0.6,0) node[right]{$V_{\mathrm{out}}$};
\draw (c) to[C,l=$C_1$,*-] ++(0,-1.6) node[ground]{};
\end{circuitikz}
"""
FIG_NAND = r"""
\begin{circuitikz}
\draw (0,3.2) node[vcc]{$V_{DD}$} -- (0,3) coordinate(top);
\draw (top) -- (-1,3) -- (-1,2.8) node[pmos,anchor=S](P1){};
\draw (top) -- (1,3) -- (1,2.8) node[pmos,anchor=S,xscale=-1](P2){};
\node[left] at (P1.G) {A}; \node[right] at (P2.G) {B};
\draw (P1.D) |- (0,1.6) coordinate(y); \draw (P2.D) |- (y);
\draw (y) to[short,*-o] (1.8,1.6) node[right]{$Y$};
\draw (y) -- (0,1.4) node[nmos,anchor=D](N1){};
\draw (N1.S) -- ++(0,-0.1) node[nmos,anchor=D](N2){};
\draw (N2.S) node[ground]{};
\node[left] at (N1.G) {A}; \node[left] at (N2.G) {B};
\end{circuitikz}
"""
FIG_NOR = r"""
\begin{circuitikz}
\draw (0,4.4) node[vcc]{$V_{DD}$} -- (0,4.2) node[pmos,anchor=S](P1){};
\draw (P1.D) -- ++(0,-0.1) node[pmos,anchor=S](P2){};
\node[left] at (P1.G) {A}; \node[left] at (P2.G) {B};
\draw (P2.D) -- (0,1.6) coordinate(y);
\draw (y) to[short,*-o] (2.2,1.6) node[right]{$Y$};
\draw (y) -- (-1,1.6) -- (-1,1.4) node[nmos,anchor=D](N1){};
\draw (y) -- (1,1.6) -- (1,1.4) node[nmos,anchor=D,xscale=-1](N2){};
\draw (N1.S) node[ground]{}; \draw (N2.S) node[ground]{};
\node[left] at (N1.G) {A}; \node[right] at (N2.G) {B};
\end{circuitikz}
"""
FIG_QUAD = r"""
\begin{circuitikz}
\draw (0,0) node[op amp](A){};
\draw (A.+) to[short,-o] ++(-0.8,0) node[left]{$V_A$};
\draw (A.-) -- ++(-0.6,0) coordinate(m) -- ++(0,-1.4) node[nmos,anchor=D](T){};
\draw (T.S) node[ground]{};
\draw (T.G) -- ++(-0.4,0) node[left]{$e_{10}$};
\draw (m) to[short,*-] ++(0,0.9) coordinate(t) to[R,l=$R_{17}$] (t -| A.out) -- (A.out);
\draw (A.out) to[short,*-o] ++(0.5,0) node[right]{$s_3$};
\end{circuitikz}
"""

c = F.chapitre("cours", "Questions de cours")

c.q("c1", r"""Pour un NMOS ($K_N=\mu_NC_{ox}W/L$, seuil $V_{TN}>0$), quelles affirmations sont vraies ?""",
    [r"Bloqué si $V_{GS}<V_{TN}$", r"Ohmique si $V_{GS}>V_{TN}$ et $V_{DS}<V_{GS}-V_{TN}$", r"Saturé si $V_{GS}>V_{TN}$ et $V_{DS}\ge V_{GS}-V_{TN}$",
     r"Saturé dès que $V_{DS}>V_{TN}$", r"En saturation, $I_{DS}$ est proportionnel à $V_{DS}$"],
    [0, 1, 2], r"""Les trois régimes :
- **bloqué** ($V_{GS}<V_{TN}$) : $I_{DS}=0$, interrupteur ouvert ;
- **ohmique** ($V_{DS}<V_{GS}-V_{TN}$) : $I_{DS}=K_N\big[(V_{GS}-V_{TN})V_{DS}-\frac{V_{DS}^2}{2}\big]$, résistance commandée ;
- **saturé** ($V_{DS}\ge V_{GS}-V_{TN}$, canal pincé) : $I_{DS}=\frac{K_N}{2}(V_{GS}-V_{TN})^2$, **indépendant de $V_{DS}$** : source de courant.
La frontière ohmique/saturé dépend de $V_{GS}-V_{TN}$, pas de $V_{TN}$ seul.""",
    ["Régimes du MOS"], figure=FIG_SYMB, multiple=True)

c.q("c2", r"""Pourquoi le courant de grille d'un MOSFET est-il nul ($I_G=0$) ?""",
    [r"La grille est isolée du canal par une couche d'oxyde", r"Parce que la grille est reliée à la masse", r"Parce que $V_{GS}<V_{TN}$", r"Il n'est nul qu'en régime saturé"],
    0, r"""La grille forme un condensateur avec le canal (Metal-Oxide-Semiconductor) : l'oxyde est un isolant, aucun courant continu ne la traverse, quel que soit le régime. Avantage majeur : un étage MOS ne charge pas l'étage qui le commande (en statique), et une porte CMOS ne consomme presque rien au repos.""",
    ["MOSFET"])

c.q("c3", r"""En régime ohmique, pour $V_{DS}\ll V_{GS}-V_{TN}$, le MOS se comporte comme une résistance $r_{DS}$. Laquelle ?""",
    [r"$r_{DS}\approx\dfrac{1}{K_N(V_{GS}-V_{TN})}$", r"$r_{DS}\approx K_N(V_{GS}-V_{TN})$", r"$r_{DS}\approx\dfrac{2}{K_N(V_{GS}-V_{TN})^2}$", r"$r_{DS}\approx\dfrac{V_{DS}}{K_N}$"],
    0, r"""$\dfrac{\partial I_{DS}}{\partial V_{DS}}=K_N(V_{GS}-V_{TN}-V_{DS})\approx K_N(V_{GS}-V_{TN})$ quand $V_{DS}$ est petit, d'où $r_{DS}=\big(\frac{\partial I_{DS}}{\partial V_{DS}}\big)^{-1}\approx\frac{1}{K_N(V_{GS}-V_{TN})}$.
C'est une **résistance commandée par $V_{GS}$** : plus $V_{GS}$ est grand, plus le MOS est « fermé ». La proposition B est la transconductance $g_m$ en saturation.""",
    ["Résistance commandée"])

c.q("c4", r"""En régime **saturé**, le MOSFET se comporte comme :""",
    [r"une source de courant commandée par $V_{GS}$, $I_D=\frac{K_N}{2}(V_{GS}-V_{TN})^2$", r"une résistance commandée par $V_{GS}$",
     r"un interrupteur fermé", r"une source de tension commandée par $V_{DS}$"],
    0, r"""Canal pincé : le courant ne dépend plus de $V_{DS}$, seulement de $V_{GS}$, avec une loi **quadratique**. On l'utilise pour amplifier (gain $-g_mR_D$) et pour les multiplieurs « quadratiques » via $(x+y)^2-(x-y)^2=4xy$.
Attention à la convention : dans ce cours $I_D=\frac{K_N}{2}(V_{GS}-V_T)^2$ (certains sujets écrivent $0{,}5K_N$, d'autres absorbent le $\frac12$ dans $K$).""",
    ["Régimes du MOS", "Source de courant"])

c.q("c5", r"""Porte CMOS ci-dessous (deux PMOS en parallèle vers $V_{DD}$, deux NMOS en série vers la masse). Quelle fonction réalise-t-elle ?""",
    [r"NAND : $Y=\overline{AB}$", r"NOR : $Y=\overline{A+B}$", r"ET : $Y=AB$", r"OU exclusif"],
    0, r"""Les NMOS en **série** ne tirent $Y$ à 0 que si $A=1$ **et** $B=1$ : $\bar Y=AB$. Les PMOS en **parallèle** tirent $Y$ à 1 dès que $A=0$ ou $B=0$. Les deux réseaux sont **duals** (série ↔ parallèle) : un seul conduit à la fois.
Table : $Y=1,1,1,0$ pour $AB=00,01,10,11$ : NAND. Une porte CMOS simple est toujours inverseuse ; pour un ET il faut ajouter un inverseur.""",
    ["CMOS", "Portes logiques"], figure=FIG_NAND)

c.q("c6", r"""Échantillonneur (schéma) : le MOS sert d'interrupteur entre $V_{\mathrm{in}}$ et $C_h$. Quelle tension grille-source faut-il utiliser pour calculer $r_{DS}$ quand $V_{\mathrm{clk}}=5$ V ?""",
    [r"$V_{GS}=V_{\mathrm{clk}}-V_{\mathrm{in}}$", r"$V_{GS}=V_{\mathrm{clk}}=5$ V", r"$V_{GS}=V_{\mathrm{in}}$", r"$V_{GS}=0$"],
    0, r"""La source du MOS n'est pas à la masse : elle est au potentiel du signal (le condensateur suit $V_{\mathrm{in}}$ quand l'interrupteur est fermé). Donc $V_{GS}=V_{\mathrm{clk}}-V_{\mathrm{in}}$ : pour $V_{\mathrm{in}}\approx2{,}5$ V, $V_{GS}\approx2{,}5$ V seulement. $r_{DS}$ varie donc avec le signal (source de distorsion). Piège classique du cours.""",
    ["Interrupteur", "Résistance commandée"], figure=FIG_ECH)

c.q("c7", r"""Transconductance d'un NMOS saturé, et gain petit signal d'un étage source commune avec une résistance de drain $R_D$ ?""",
    [r"$g_m=K_N(V_{GS}-V_{TN})$ ; gain $-g_mR_D$", r"$g_m=\frac{K_N}{2}(V_{GS}-V_{TN})^2$ ; gain $g_mR_D$",
     r"$g_m=\frac{1}{K_N(V_{GS}-V_{TN})}$ ; gain $-R_D/g_m$", r"$g_m=K_N$ ; gain $-K_NR_D$"],
    0, r"""$g_m=\dfrac{\partial I_D}{\partial V_{GS}}=K_N(V_{GS}-V_{TN})$ (dérivée de la loi quadratique). Une petite variation $v_{gs}$ donne $i_d=g_mv_{gs}$, qui traverse $R_D$ : $v_{\mathrm{out}}=-R_Di_d$ (la tension de drain baisse quand le courant augmente), d'où le gain $-g_mR_D$.""",
    ["Petit signal", "Amplification"])

e = F.chapitre("exos", "Exercices", page=19)

e.num("e1", r"""NMOS en régime ohmique : $K_N=7{,}5\ \mathrm{mA/V^2}$, $V_{TN}=0{,}74$ V, $V_{GS}=1{,}94$ V, $V_{DS}$ très petit. Résistance $r_{DS}$ (en Ω) ?""",
      111.1, r"""$r_{DS}\approx\dfrac{1}{K_N(V_{GS}-V_{TN})}=\dfrac{1}{7{,}5\cdot10^{-3}\times1{,}2}=\dfrac{1}{9\cdot10^{-3}}\approx111\ \Omega$.""",
      unite="Ω", tol_rel=0.02, notions=["Résistance commandée"])

e.num("e2", r"""Échantillonneur (schéma) : condensateur de maintien $C_h=400\ \mathrm{pF}$. On veut une bande passante d'au moins 2 MHz pendant la phase de suivi. Valeur maximale de $r_{DS}$ (en Ω) ?""",
      199, r"""Fermé, le MOS et $C_h$ forment un passe-bas RC de coupure $f_c=\frac{1}{2\pi r_{DS}C_h}$. Il faut $f_c\ge2$ MHz :
$$r_{DS}\le\frac{1}{2\pi\times2\cdot10^6\times400\cdot10^{-12}}\approx199\ \Omega$$""",
      unite="Ω", tol_rel=0.02, notions=["Interrupteur"], figure=FIG_ECH)

e.num("e3", r"""Suite : $\mu_nC_{ox}=750\ \mathrm{\mu A/V^2}$, $V_{th}=0{,}74$ V, $V_{\mathrm{clk}}=5$ V, signal centré sur 2,5 V, $L=1\ \mathrm{\mu m}$. Quelle largeur $W$ (en µm) donne $r_{DS}=200\ \Omega$ ?""",
      3.79, r"""$V_{GS}=V_{\mathrm{clk}}-V_{\mathrm{in}}\approx5-2{,}5=2{,}5$ V (la source suit le signal), donc $V_{GS}-V_{th}=1{,}76$ V.
$\dfrac WL=\dfrac{1}{r_{DS}\,\mu_nC_{ox}(V_{GS}-V_{th})}=\dfrac{1}{200\times750\cdot10^{-6}\times1{,}76}\approx3{,}8$, soit $W\approx3{,}8\ \mathrm{\mu m}$.
En prenant à tort $V_{GS}=5$ V on trouverait un transistor deux fois trop petit.""",
      unite="µm", tol_rel=0.03, notions=["Interrupteur", "Résistance commandée"])

e.num("e4", r"""Multiplieur (schéma) : non inverseur dont la résistance vers la masse est le MOS en ohmique. $R=1\ \mathrm{k\Omega}$, $\mu_nC_{ox}W/L=7{,}5\ \mathrm{mA/V^2}$, $V_{th}=0{,}74$ V. Quelle tension $V_2$ (en V) donne un gain $V_s/V_1=10$ ?""",
      1.94, r"""Non inverseur : $H=1+\dfrac{R}{r_{DS}}=10\Rightarrow r_{DS}=\dfrac{R}{9}\approx111\ \Omega$.
$r_{DS}=\dfrac{1}{K(V_2-V_{th})}\Rightarrow V_2=V_{th}+\dfrac{1}{Kr_{DS}}=0{,}74+\dfrac{1}{7{,}5\cdot10^{-3}\times111}\approx1{,}94$ V.
En développant, $V_s=\big(1+RK(V_2-V_{th})\big)V_1=\alpha V_1V_2+\beta V_1$ : le montage **multiplie** $V_1$ et $V_2$. Il faut $V_1=V_{DS}\le V_2-V_{th}$ pour rester ohmique.""",
      unite="V", tol=0.02, notions=["Résistance commandée", "Multiplieur"], figure=FIG_MULT)

e.num("e5", r"""NMOS avec $K_N=2\ \mathrm{mA/V^2}$, $V_{TN}=1$ V, $V_{GS}=3$ V et $V_{DS}=5$ V. Courant $I_{DS}$ (en mA) ?""",
      4, r"""Vérification du régime : $V_{GS}-V_{TN}=2$ V et $V_{DS}=5\ \mathrm{V}\ge2$ V : **saturé**.
$I_{DS}=\frac{K_N}{2}(V_{GS}-V_{TN})^2=1\times4=4$ mA.""",
      unite="mA", tol_rel=0.01, notions=["Régimes du MOS"])

e.num("e6", r"""Même NMOS ($K_N=2\ \mathrm{mA/V^2}$, $V_{TN}=1$ V, $V_{GS}=3$ V) mais avec $V_{DS}=1$ V. Courant $I_{DS}$ (en mA) ?""",
      3, r"""$V_{DS}=1\ \mathrm{V}<V_{GS}-V_{TN}=2$ V : régime **ohmique** (la formule de saturation donnerait 4 mA, faux).
$I_{DS}=K_N\big[(V_{GS}-V_{TN})V_{DS}-\frac{V_{DS}^2}{2}\big]=2\times[2\times1-0{,}5]=3$ mA.
Toujours vérifier le régime avant d'appliquer une formule.""",
      unite="mA", tol_rel=0.01, notions=["Régimes du MOS"])

e.num("e7", r"""Inverseur NMOS à charge résistive (schéma) : $V_{DD}=5$ V, $R_1=10\ \mathrm{k\Omega}$, et le MOS passant a $r_{ds}=100\ \Omega$. Niveau bas de $V_{\mathrm{out}}$ (en mV) ?""",
      49.5, r"""MOS passant : pont diviseur $V_{\mathrm{out}}=V_{DD}\dfrac{r_{ds}}{r_{ds}+R_1}=5\times\dfrac{100}{10\,100}\approx49{,}5$ mV.
Niveau haut (MOS bloqué) : $V_{DD}=5$ V. La caractéristique est décroissante : c'est un **inverseur logique**.""",
      unite="mV", tol_rel=0.02, notions=["Interrupteur", "Portes logiques"], figure=FIG_INVR)

e.q("e8", r"""Même inverseur, avec $C_1=10\ \mathrm{nF}$ en sortie. On estime chaque transition à $5\tau$. Durées de la montée (MOS qui se bloque) et de la descente (MOS qui conduit) ?""",
    [r"Montée $\approx500\ \mathrm{\mu s}$, descente $\approx5\ \mathrm{\mu s}$", r"Montée $\approx5\ \mathrm{\mu s}$, descente $\approx500\ \mathrm{\mu s}$",
     r"Les deux $\approx500\ \mathrm{\mu s}$", r"Les deux $\approx5\ \mathrm{\mu s}$"],
    0, r"""**Montée** : MOS bloqué, $C_1$ se charge à travers $R_1$ : $5R_1C_1=5\times10^4\times10^{-8}=500\ \mathrm{\mu s}$.
**Descente** : MOS passant, $C_1$ se décharge à travers $r_{ds}\parallel R_1\approx99\ \Omega$ : $5\times99\times10^{-8}\approx5\ \mathrm{\mu s}$.
Cette asymétrie (et la consommation permanente quand le MOS conduit) explique pourquoi on a remplacé $R_1$ par un PMOS : c'est le **CMOS**.""",
    ["Interrupteur", "CMOS"], figure=FIG_INVR)

e.num("e9", r"""Le même NMOS ($K=3{,}3\ \mathrm{mA/V^2}$, $V_{th}=2$ V) est polarisé en saturation avec $V_{GS}=2{,}5$ V, $R_1=10\ \mathrm{k\Omega}$. Gain petit signal basse fréquence $v_{\mathrm{out}}/v_{\mathrm{in}}$ ?""",
      -16.5, r"""$g_m=K(V_{GS}-V_{th})=3{,}3\cdot10^{-3}\times0{,}5=1{,}65$ mS. Source commune : $\dfrac{v_{\mathrm{out}}}{v_{\mathrm{in}}}=-g_mR_1=-1{,}65\cdot10^{-3}\times10^4\approx-16{,}5$.
(Le corrigé arrondit à $-17$ avec $K=1/300$ A/V².)""",
      tol=0.6, notions=["Petit signal", "Amplification"])

e.q("e10", r"""Multiplieur à MOS saturés (schéma, deux opérateurs identiques). On calcule $s_3-s_4$ avec $e_{10}=V_0+e_a+e_b$ et $e_{11}=V_0+e_a-e_b$, sachant que $s_3=V_A-\frac{R_{17}K_N}{2}(e_{10}-V_T)^2$. Quelle identité fait apparaître le produit $e_ae_b$ ?""",
    [r"$(x+y)^2-(x-y)^2=4xy$", r"$(x+y)^2+(x-y)^2=2(x^2+y^2)$", r"$x^2-y^2=(x-y)(x+y)$ avec $x=e_a$, $y=e_b$", r"$\sin a-\sin b=2\cos\frac{a+b}2\sin\frac{a-b}2$"],
    0, r"""Avec $x=e_a+V_0-V_T$ et $y=e_b$ : $s_3-s_4=-\frac{R_{17}K_N}{2}\big[(x+y)^2-(x-y)^2\big]=-2R_{17}K_N\,x\,y=-2R_{17}K_N(e_a+V_0-V_T)e_b$.
On retire ensuite le terme parasite $-2R_{17}K_N(V_0-V_T)e_b$ pour garder $Ae_ae_b$ avec $A=-2R_{17}K_N$. Cette identité est le cœur de tout multiplieur quadratique.""",
    ["Multiplieur", "Source de courant"], figure=FIG_QUAD)

e.q("e11", r"""Porte CMOS ci-dessous (PMOS en série vers $V_{DD}$, NMOS en parallèle vers la masse). Fonction réalisée ?""",
    [r"NOR : $Y=\overline{A+B}$", r"NAND : $Y=\overline{AB}$", r"OU : $Y=A+B$", r"ET : $Y=AB$"],
    0, r"""NMOS en **parallèle** : $Y$ est tiré à 0 dès que $A=1$ ou $B=1$, donc $\bar Y=A+B$. PMOS en **série** : $Y$ ne monte à 1 que si $A=0$ et $B=0$. C'est la NOR. Pour obtenir un OU, on ajoute un inverseur CMOS (1 PMOS + 1 NMOS).""",
    ["CMOS", "Portes logiques"], figure=FIG_NOR)
