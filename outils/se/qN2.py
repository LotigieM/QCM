from commun import Fichier

F = Fichier("SE_N2_Boole_portes", "n2", "N2 — Algèbre de Boole, portes logiques et synthèse combinatoire", page=26)

FIG_PORTES = r"""
\begin{circuitikz}[scale=0.85,transform shape]
\foreach \x/\t/\n in {0/and port/(1),2.6/or port/(2),5.2/nand port/(3),7.8/nor port/(4),10.4/xor port/(5)}{
 \draw (\x,0) node[\t](g){};
 \node[below] at (\x-0.3,-0.8) {\n};}
\end{circuitikz}
"""
FIG_NN = r"""
\begin{circuitikz}
\draw (0,1) node[nand port](g1){};
\draw (0,-1) node[nand port](g2){};
\draw (2.6,0) node[nand port](g3){};
\draw (g1.in 1) -- ++(-0.4,0) node[left]{$a$};
\draw (g1.in 2) -- ++(-0.4,0) node[left]{$b$};
\draw (g2.in 1) -- ++(-0.4,0) node[left]{$c$};
\draw (g2.in 2) -- ++(-0.4,0) node[left]{$d$};
\draw (g1.out) -| (g3.in 1); \draw (g2.out) -| (g3.in 2);
\draw (g3.out) -- ++(0.4,0) node[right]{$S$};
\end{circuitikz}
"""
FIG_MYST = r"""
\begin{circuitikz}
\draw (0,1.2) node[nand port](g1){};
\draw (2.4,2) node[nand port](g2){};
\draw (2.4,0.4) node[nand port](g3){};
\draw (4.8,1.2) node[nand port](g4){};
\coordinate (A) at (-2,2.2); \coordinate (B) at (-2,0.2);
\node[left] at (A) {$a$}; \node[left] at (B) {$b$};
\draw (A) -- ++(0.6,0) coordinate(a1) |- (g1.in 1); \draw (a1) to[short,*-] (a1 |- g2.in 1) -- (g2.in 1);
\draw (B) -- ++(0.9,0) coordinate(b1) |- (g1.in 2); \draw (b1) to[short,*-] (b1 |- g3.in 2) -- (g3.in 2);
\draw (g1.out) -- ++(0.3,0) coordinate(m); \draw (m) |- (g2.in 2); \draw (m) to[short,*-] (m |- g3.in 1) -- (g3.in 1);
\draw (g2.out) -| (g4.in 1); \draw (g3.out) -| (g4.in 2);
\draw (g4.out) -- ++(0.4,0) node[right]{$S$};
\end{circuitikz}
"""
FIG_CMOS = r"""
\begin{circuitikz}
\draw (0,0) node[nmos](N1){};
\draw (N1.S) -- ++(0,-0.2) coordinate(m);
\draw (m) -- ++(-0.8,0) -- ++(0,-0.2) node[nmos,anchor=D](N2){};
\draw (m) -- ++(0.8,0) -- ++(0,-0.2) node[nmos,anchor=D,xscale=-1](N3){};
\draw (N2.S) -- ++(0,-0.2) coordinate(b); \draw (N3.S) -- ++(0,-0.2) -| (b);
\draw ($(b)+(0.8,0)$) node[ground]{};
\draw (b) -- ($(b)+(0.8,0)$);
\node[left] at (N1.G) {$a$}; \node[left] at (N2.G) {$b$}; \node[right] at (N3.G) {$c$};
\draw (N1.D) -- ++(0,0.3) to[short,-o] ++(0,0.2) node[above]{$Y$};
\end{circuitikz}
"""

c = F.chapitre("cours", "Questions de cours")

c.q("c1", r"""Identifier les portes ci-dessous, de (1) à (5).""",
    [r"ET, OU, NAND, NOR, OU exclusif", r"OU, ET, NOR, NAND, OU exclusif", r"ET, OU, NOR, NAND, XNOR", r"NAND, NOR, ET, OU, OU exclusif"],
    0, r"""Forme « en D » : ET ; forme courbe pointue : OU ; un **rond** en sortie signifie une complémentation (NAND = ET suivi de NON, NOR = OU suivi de NON) ; double arc à l'entrée : OU exclusif (XOR). Une XNOR aurait en plus un rond en sortie.""",
    ["Portes logiques"], figure=FIG_PORTES, melanger=False)

c.q("c2", r"""Quelles égalités booléennes sont **vraies** ?""",
    [r"$\overline{a+b}=\bar a\,\bar b$", r"$\overline{ab}=\bar a+\bar b$", r"$\overline{ab}=\bar a\,\bar b$", r"$a+bc=(a+b)(a+c)$", r"$1+1=0$"],
    [0, 1, 3], r"""Les lois de **De Morgan** : on complémente chaque variable **et** on échange ET et OU. $\overline{ab}=\bar a\,\bar b$ est l'erreur classique (on ne « distribue » pas la barre sans changer l'opérateur).
$a+bc=(a+b)(a+c)$ est la distributivité de $+$ sur $\cdot$, vraie en algèbre de Boole (développez : $a+ac+ab+bc=a+bc$). En booléen, $1+1=1$.""",
    ["De Morgan", "Algèbre de Boole"], multiple=True)

c.q("c3", r"""À quoi se simplifie $a+\bar a\,b$ ?""",
    [r"$a+b$", r"$a$", r"$b$", r"$a\,b$"],
    0, r"""$a+\bar ab=(a+\bar a)(a+b)=1\cdot(a+b)=a+b$ (distributivité de + sur ·). Intuition : si $a=1$ le résultat vaut 1 ; si $a=0$, il vaut $b$. C'est bien $a+b$. À ne pas confondre avec l'absorption $a+ab=a$.""",
    ["Algèbre de Boole", "Simplification"])

c.q("c4", r"""Pourquoi dit-on que la NAND est une porte **universelle** ?""",
    [r"On peut réaliser n'importe quelle fonction logique avec uniquement des NAND", r"Elle est la seule porte réalisable en CMOS",
     r"Elle a un temps de propagation nul", r"Elle peut avoir un nombre quelconque d'entrées"],
    0, r"""Avec des NAND seules on obtient l'inverseur ($\overline{a\cdot a}=\bar a$, entrées reliées), le ET (NAND + inverseur) et le OU ($\overline{\bar a\,\bar b}=a+b$). Comme {ET, OU, NON} permet tout, la NAND aussi. La NOR est également universelle.""",
    ["Portes logiques"])

c.q("c5", r"""Une fonction est écrite en **somme de produits** (par exemple $ab+cd$). Comment la réaliser avec uniquement des NAND ?""",
    [r"Deux couches de NAND : $ab+cd=\overline{\overline{ab}\cdot\overline{cd}}$", r"Une NAND par variable puis une NOR",
     r"Une seule NAND à 4 entrées", r"Des NAND puis un inverseur final obligatoire"],
    0, r"""De Morgan : $\overline{\overline{ab}\cdot\overline{cd}}=\overline{\overline{ab}}+\overline{\overline{cd}}=ab+cd$. On remplace chaque porte de la réalisation ET/OU par une NAND : les doubles barres s'éliminent, **sans inverseur final**. De même, un produit de sommes se réalise en NOR–NOR.""",
    ["Synthèse", "NAND-NAND"], figure=FIG_NN)

c.q("c6", r"""D'où vient principalement la consommation d'un circuit CMOS ?""",
    [r"Des commutations : charge et décharge des capacités, $P\approx CV^2f$", r"D'un courant permanent entre $V_{DD}$ et la masse au repos",
     r"Du courant de grille des transistors", r"Elle est indépendante de la fréquence d'horloge"],
    0, r"""Au repos, un seul des deux réseaux (PMOS ou NMOS) conduit : pas de chemin entre $V_{DD}$ et la masse, consommation statique quasi nulle (et $I_G=0$). À chaque commutation, on charge puis décharge les capacités : **consommation dynamique** $P\approx CV^2f$, proportionnelle à la fréquence et au carré de la tension. C'est pour cela qu'on baisse la tension d'alimentation et qu'on plafonne la fréquence.""",
    ["CMOS", "Consommation"])

c.q("c7", r"""Expression du OU exclusif $a\oplus b$ ?""",
    [r"$\bar a\,b+a\,\bar b$", r"$a\,b+\bar a\,\bar b$", r"$a+b$", r"$\overline{a\,b}$"],
    0, r"""$a\oplus b=1$ quand les deux entrées sont **différentes** : lignes $01$ et $10$, d'où $\bar ab+a\bar b$. La proposition B est le XNOR (égalité, noté $a\odot b$). $a+b$ diffère du XOR pour $a=b=1$.""",
    ["Portes logiques"])

c.q("c8", r"""En CMOS, comment construit-on le réseau PMOS d'une porte à partir de son réseau NMOS ?""",
    [r"On prend le réseau **dual** : NMOS en série ↔ PMOS en parallèle, et inversement", r"On recopie le même réseau avec des PMOS",
     r"On met tous les PMOS en série", r"On n'en met pas : une résistance suffit"],
    0, r"""Le réseau NMOS (vers la masse) conduit quand la sortie doit valoir 0 ; le réseau PMOS (vers $V_{DD}$) doit conduire exactement dans les cas complémentaires. Par De Morgan, cela revient à échanger série et parallèle. Si les deux réseaux pouvaient conduire ensemble : court-circuit ; si aucun ne conduisait : sortie flottante.""",
    ["CMOS"])

e = F.chapitre("exos", "Exercices", page=27)

e.q("e1", r"""Simplifier $f=\bar a\,\bar b\,c+\bar a\,b\,c+a\,b\,c$.""",
    [r"$c\,(\bar a+b)$", r"$\bar a\,c$", r"$b\,c$", r"$c$"],
    0, r"""$\bar a\bar bc+\bar abc=\bar ac(\bar b+b)=\bar ac$. Donc $f=\bar ac+abc=c(\bar a+ab)=c(\bar a+b)$ (avec $\bar a+ab=\bar a+b$).
Vérification sur la table : $f=1$ pour $abc=001,011,111$, c'est-à-dire $c=1$ et ($a=0$ ou $b=1$).""",
    ["Simplification"])

e.q("e2", r"""Fonction **majorité** de trois bits $a,b,c$ (vaut 1 si au moins deux entrées valent 1). Expression simplifiée ?""",
    [r"$ab+bc+ac$", r"$abc$", r"$a+b+c$", r"$a\oplus b\oplus c$"],
    0, r"""Mintermes : $\bar abc,\ a\bar bc,\ ab\bar c,\ abc$. On regroupe chacun des trois premiers avec $abc$ (qui peut servir plusieurs fois, $x+x=x$) : $\bar abc+abc=bc$, $a\bar bc+abc=ac$, $ab\bar c+abc=ab$. D'où $S=ab+bc+ac$. C'est aussi la retenue d'un additionneur complet.""",
    ["Synthèse"])

e.q("e3", r"""Chariot de manutention : il n'avance que si l'opérateur appuie sur $P$ et s'il est vide, ou s'il porte une pièce d'environ 40 kg. Capteurs de poids : $A=1$ dès 3 kg, $B=1$ dès 35 kg, $C=1$ dès 45 kg. Expression de $S$ ?""",
    [r"$S=\bar C\,P\,(\bar A\bar B+AB)$", r"$S=P\,(\bar A+B)$", r"$S=P\,\bar A\,\bar B\,\bar C$", r"$S=P\,(A\oplus B)\,\bar C$"],
    0, r"""Vide : $A=B=C=0$. Pièce de 40 kg : $A=B=1$, $C=0$. Donc $S=P\bar A\bar B\bar C+PAB\bar C=\bar CP(\bar A\bar B+AB)=\bar CP\,\overline{A\oplus B}$.
La proposition C oublie le cas chargé ; la D est l'inverse ($A\oplus B$ correspond à une charge entre 3 et 35 kg). En NAND : $S=\overline{\overline{\bar A\bar B\bar CP}\cdot\overline{AB\bar CP}}$.""",
    ["Synthèse"])

e.q("e4", r"""Trois unités calculent le même bit $D_0,D_1,D_2$. On veut $E=1$ dès qu'une unité est en désaccord avec les autres. Expression de $E$ ?""",
    [r"$E=\overline{D_0D_1D_2+\bar D_0\bar D_1\bar D_2}$", r"$E=D_0\oplus D_1$", r"$E=D_0D_1+D_1D_2+D_0D_2$", r"$E=\overline{D_0+D_1+D_2}$"],
    0, r"""Il n'y a pas d'erreur seulement si les trois bits sont égals : $000$ ou $111$. Donc $E=\overline{D_0D_1D_2+\bar D_0\bar D_1\bar D_2}$, qu'on peut réécrire $\overline{D_0D_1D_2+\overline{D_0+D_1+D_2}}$ : une NOR de [ET à 3 entrées] et [NOR à 3 entrées]. La proposition C est le résultat majoritaire $S$, pas l'indicateur d'erreur.""",
    ["Synthèse"])

e.q("e5", r"""Que réalise le circuit ci-dessous (4 NAND à deux entrées) ?""",
    [r"$S=a\oplus b$ (OU exclusif)", r"$S=ab$", r"$S=\overline{a\oplus b}$", r"$S=a+b$"],
    0, r"""Soit $m=\overline{ab}$. Les deux NAND du milieu donnent $\overline{a\,m}$ et $\overline{b\,m}$, et la dernière : $S=\overline{\overline{am}\cdot\overline{bm}}=am+bm=(a+b)\overline{ab}=(a+b)(\bar a+\bar b)=a\bar b+\bar ab$.
C'est la réalisation classique du XOR avec 4 NAND (la NAND est universelle).""",
    ["NAND-NAND", "Portes logiques"], figure=FIG_MYST)

e.q("e6", r"""Réseau NMOS d'une porte CMOS (schéma) : $a$ en série avec ($b$ en parallèle avec $c$). Quelle est la fonction de sortie $Y$, et le réseau PMOS associé ?""",
    [r"$Y=\overline{a\,(b+c)}$ ; PMOS : $a$ en parallèle avec ($b$ en série avec $c$)", r"$Y=a\,(b+c)$ ; PMOS identique",
     r"$Y=\overline{a+bc}$ ; PMOS : $a$ en série avec ($b$ parallèle $c$)", r"$Y=\overline{a\,(b+c)}$ ; PMOS : $a$ en série avec ($b$ parallèle $c$)"],
    0, r"""Le réseau NMOS tire la sortie à 0 quand il conduit : série = ET, parallèle = OU, donc il conduit quand $a(b+c)=1$, et $Y=\overline{a(b+c)}$.
Le réseau PMOS est le **dual** : la série devient parallèle et inversement, soit $a$ en parallèle avec ($b$ série $c$). Il conduit quand $\bar a+\bar b\bar c=\overline{a(b+c)}$ : exactement le complément.""",
    ["CMOS"], figure=FIG_CMOS)

e.num("e7", r"""Un bloc CMOS présente une capacité commutée équivalente $C=10\ \mathrm{pF}$, alimenté sous 3,3 V et commutant à 100 MHz. Puissance dynamique $P\approx CV^2f$ (en mW) ?""",
      10.89, r"""$P=10^{-11}\times3{,}3^2\times10^8=10^{-3}\times10{,}89\approx10{,}9$ mW. Passer à 1,8 V diviserait cette puissance par $(3{,}3/1{,}8)^2\approx3{,}4$.""",
      unite="mW", tol_rel=0.02, notions=["Consommation"])

e.num("e8", r"""Combien de fonctions booléennes **différentes** de deux variables existe-t-il ?""",
      16, r"""La table de vérité a $2^2=4$ lignes, et chaque ligne peut valoir 0 ou 1 : $2^4=16$ fonctions (dont les constantes 0 et 1, $a$, $b$, $\bar a$, $\bar b$, ET, OU, NAND, NOR, XOR, XNOR, et les implications). Pour $n$ variables : $2^{2^n}$.""",
      tol=0, notions=["Algèbre de Boole"])

e.q("e9", r"""Simplifier $(a+b)(a+\bar b)$.""",
    [r"$a$", r"$a+b$", r"$1$", r"$ab$"],
    0, r"""Distributivité de + sur · : $(a+b)(a+\bar b)=a+b\bar b=a+0=a$. Ou en développant : $a+a\bar b+ab+b\bar b=a(1+\bar b+b)=a$.""",
    ["Simplification"])

e.num("e10", r"""Combien de portes NAND à deux entrées faut-il au minimum pour réaliser un **ET** à deux entrées ?""",
      2, r"""$ab=\overline{\overline{ab}}$ : une NAND donne $\overline{ab}$, une seconde NAND dont les deux entrées sont reliées sert d'inverseur. Total : **2**. (OU : 3 NAND ; XOR : 4 NAND.)""",
      tol=0, notions=["Portes logiques", "NAND-NAND"])
