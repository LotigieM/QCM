from commun import Fichier

F = Fichier("SE_N3_Fonctions_combinatoires", "n3", "N3 — Fonctions combinatoires usuelles, retards et aléas", page=29)

FIG_ALEA = r"""
\begin{circuitikz}[baseline=(o.out)]
\draw (1.6,0.8) node[and port](g1){}; \draw (1.6,-0.8) node[and port](g2){}; \draw (3.6,0) node[or port](o){};
\draw (-0.4,-0.52) node[not port,scale=0.6](n){};
\draw (g1.in 1) -- ++(-2.3,0) coordinate(aa) node[left]{$A$};
\draw ($(aa)+(0.4,0)$) node[circ]{} |- (n.in); \draw (n.out) -- (g2.in 1);
\draw (g1.in 2) -- ++(-0.4,0) node[left]{$B$}; \draw (g2.in 2) -- ++(-0.4,0) node[left]{$C$};
\draw (g1.out) -| (o.in 1); \draw (g2.out) -| (o.in 2); \draw (o.out) -- ++(0.3,0) node[right]{$F$};
\end{circuitikz}
"""
FIG_ALEA_T = r"""
\begin{tikztimingtable}[timing/slope=0,timing/rowdist=3.2ex,xscale=3,yscale=1.4,font=\footnotesize]
$A$ & 3H4L \\
$\bar A$ (retardé de $\tau$) & 4L3H \\
$AB$ & 3H4L \\
$\bar AC$ & 4L3H \\
$F$ & 3H1L3H \\
\end{tikztimingtable}
"""
FIG_ADD = r"""
\begin{circuitikz}[scale=0.85,transform shape]
\draw (0,1) node[xor port,scale=1.3](x1){}; \draw (2.6,0.72) node[xor port](x2){};
\draw (2.6,-0.6) node[and port](a1){}; \draw (2.6,-1.7) node[and port](a2){};
\draw (4.6,-1.15) node[or port](o1){};
\draw (x1.in 1) -- ++(-1.5,0) node[left]{$a_i$}; \draw (x1.in 2) -- ++(-1.5,0) node[left]{$b_i$};
\draw ($(x1.in 1)+(-1.1,0)$) node[circ]{} |- (a2.in 1);
\draw ($(x1.in 2)+(-0.7,0)$) node[circ]{} |- (a2.in 2);
\draw (x1.out) -- ++(0.35,0) coordinate(p) node[circ]{} |- (x2.in 1); \draw (p) |- (a1.in 1);
\draw (x2.in 2) -- ++(-0.4,0) coordinate(q) node[circ]{} -- ++(0,1.0) node[above]{$r_{i-1}$}; \draw (q) |- (a1.in 2);
\draw (x2.out) -- ++(0.4,0) node[right]{$s_i$};
\draw (a1.out) -| (o1.in 1); \draw (a2.out) -| (o1.in 2); \draw (o1.out) -- ++(0.3,0) node[right]{$r_i$};
\end{circuitikz}
"""
FIG_DEC = r"""
\begin{tikzpicture}[font=\footnotesize,>={Stealth},dec/.style={draw,minimum width=1.3cm,minimum height=1.9cm,align=center}]
\node[dec] (d0) at (0,0) {DEC\\3 $\to$ 8};
\draw[<-] ($(d0.west)+(0,0.5)$) -- ++(-0.8,0) node[left]{$A_5A_4A_3$};
\draw[<-] ($(d0.west)+(0,-0.5)$) -- ++(-0.8,0) node[left]{EN $=1$};
\foreach \k/\y/\l in {0/2.4/{0--7},1/0.8/{8--15},7/-2.4/{56--63}}{
 \node[dec,minimum height=1.3cm] (e\k) at (4.2,\y) {DEC};
 \draw[->] (d0.east) ++(0,{0.7-0.2*\k}) -- ++(0.8,0) |- ($(e\k.west)+(0,-0.3)$);
 \draw[<-] ($(e\k.west)+(0,0.3)$) -- ++(-0.4,0) node[left,font=\scriptsize]{$A_2A_1A_0$};
 \draw[->] (e\k.east) -- ++(0.6,0) node[right]{sorties \l};}
\node at (4.2,-0.85) {$\vdots$};
\end{tikzpicture}
"""
FIG_MUX = r"""
\begin{tikzpicture}[font=\footnotesize,>={Stealth}]
\draw (0,-1.6) -- (0,1.6) -- (1.4,1.0) -- (1.4,-1.0) -- cycle;
\foreach \i/\y in {0/1.2,1/0.4,2/-0.4,3/-1.2}{\draw[<-] (0,\y) -- ++(-0.6,0) node[left]{$A_\i$};}
\draw[->] (1.4,0) -- ++(0.6,0) node[right]{$S$};
\draw[<-] (0.5,-1.4) -- ++(0,-0.6) node[below]{$s_1$};
\draw[<-] (0.9,-1.2) -- ++(0,-0.8) node[below]{$s_0$};
\node at (0.7,0) {MUX};
\end{tikzpicture}
"""

c = F.chapitre("cours", "Questions de cours")

c.q("c1", r"""Décodeur à $n$ entrées d'adresse et une entrée de validation EN. Que valent ses sorties ?""",
    [r"$2^n$ sorties ; seule celle dont le numéro est sur les entrées vaut EN, les autres valent 0", r"$n$ sorties qui recopient les entrées",
     r"$2^n$ sorties toutes égales à EN", r"Une seule sortie qui vaut l'entrée sélectionnée"],
    0, r"""$Y_i=\mathrm{EN}\cdot m_i(A)$ où $m_i$ est le minterme numéro $i$ des entrées d'adresse. Si EN = 0, toutes les sorties sont à 0 : c'est ce qui permet la **mise en cascade** (un décodeur de poids forts valide un décodeur de poids faibles). La proposition D décrit un multiplexeur.""",
    ["Décodeur"])

c.q("c2", r"""Quel est le lien entre un décodeur et un **démultiplexeur** ?""",
    [r"C'est le même circuit : la donnée à aiguiller est appliquée sur EN", r"Le démultiplexeur est un décodeur sans entrée EN",
     r"Le démultiplexeur a $2^n$ entrées et une sortie", r"Aucun"],
    0, r"""Le démultiplexeur aiguille une donnée $D$ vers la sortie choisie : $Y_i=D\cdot m_i$. C'est exactement le décodeur avec $D$ sur EN. Le **multiplexeur** fait l'inverse : $2^n$ entrées, une sortie $S=\sum_i m_i(\mathrm{sel})A_i$.""",
    ["Décodeur", "Multiplexeur"])

c.q("c3", r"""Additionneur complet (schéma). Que valent la somme $s_i$ et la retenue $r_i$ ?""",
    [r"$s_i=a_i\oplus b_i\oplus r_{i-1}$ et $r_i=a_ib_i+r_{i-1}(a_i\oplus b_i)$", r"$s_i=a_i+b_i+r_{i-1}$ et $r_i=a_ib_ir_{i-1}$",
     r"$s_i=a_i\oplus b_i$ et $r_i=a_ib_i$", r"$s_i=a_ib_i$ et $r_i=a_i\oplus b_i$"],
    0, r"""La somme vaut 1 quand un nombre **impair** d'entrées vaut 1 : triple OU exclusif. La retenue vaut 1 quand au moins deux entrées valent 1 (fonction majorité) : $r_i=a_ib_i+a_ir_{i-1}+b_ir_{i-1}=a_ib_i+r_{i-1}(a_i\oplus b_i)$, la seconde forme réutilisant le XOR déjà calculé. La proposition C est le **demi**-additionneur (sans retenue entrante).""",
    ["Additionneur"], figure=FIG_ADD)

c.q("c4", r"""Comment définit-on le **retard** d'un circuit combinatoire ?""",
    [r"Le retard du plus long chemin (somme des retards des portes traversées), entrée → sortie", r"Le retard de la porte la plus lente",
     r"La moyenne des retards de toutes les portes", r"Le retard du chemin le plus court"],
    0, r"""Modèle : circuit parfait + retard pur par porte ($t_{PLH}$, $t_{PHL}$ mesurés à 50 %). Le retard d'un chemin est la somme des retards traversés ; le circuit n'est stable qu'après le plus long : c'est le **chemin critique**. Il limite la fréquence d'horloge du système.""",
    ["Retards", "Chemin critique"])

c.q("c5", r"""Quelles affirmations sur les **aléas** sont vraies ?""",
    [r"Un aléa statique : la sortie devait rester constante et change un nombre pair de fois", r"Un aléa dynamique : la sortie devait changer une fois et change un nombre impair de fois (≥ 3)",
     r"En logique synchrone, les bascules échantillonnent après stabilisation : les aléas sont filtrés", r"Un aléa signifie que la table de vérité est fausse"],
    [0, 1, 2], r"""Un aléa est une transition parasite due à des retards différents selon les chemins : la table de vérité est juste, c'est le **régime transitoire** qui est faux. En synchrone, on ne lit la sortie qu'au front suivant, après stabilisation : sans conséquence logique (mais une consommation inutile). Il est gênant en asynchrone : horloge, reset, entrée de bascule non synchronisée.""",
    ["Aléas"], multiple=True)

c.q("c6", r"""Pourquoi un additionneur à **propagation de retenue** ($n$ cellules en chaîne) est-il lent ?""",
    [r"La retenue doit traverser toutes les cellules : le retard croît proportionnellement à $n$", r"Parce que chaque cellule contient une bascule",
     r"Parce que le XOR est la porte la plus lente", r"Il n'est pas lent : toutes les cellules travaillent en parallèle"],
    0, r"""Chaque cellule attend la retenue de la précédente : environ 2 couches de portes par bit, soit $\approx2n$ couches. Les circuits itératifs sont simples (cellules identiques) mais leur retard est linéaire en $n$ ; on les accélère par anticipation de retenue (*carry look-ahead*).""",
    ["Additionneur", "Retards"])

e = F.chapitre("exos", "Exercices", page=30)

e.num("e1", r"""Une horloge doit allumer une seule LED parmi 60. Combien de bits faut-il pour coder le numéro de la LED (0 à 59) ?""",
      6, r"""Il faut $2^N\ge60$ : $2^5=32$ ne suffit pas, $2^6=64$ convient. **6 bits** (4 codes inutilisés).""",
      tol=0, notions=["Codage", "Décodeur"])

e.num("e2", r"""On ne dispose que de décodeurs 3 → 8 avec entrée de validation EN. Combien en faut-il pour un décodeur 6 → 64 (schéma) ?""",
      9, r"""Un premier décodeur reçoit les poids forts $A_5A_4A_3$ ; chacune de ses 8 sorties valide (EN) un décodeur qui reçoit les poids faibles $A_2A_1A_0$. Total : $1+8=9$ circuits, 64 sorties.""",
      tol=0, notions=["Décodeur"], figure=FIG_DEC)

e.num("e3", r"""Combien de décodeurs 2 → 4 avec validation faut-il pour réaliser un décodeur 4 → 16 ?""",
      5, r"""Même principe : un décodeur pour les 2 bits de poids fort, dont les 4 sorties valident 4 décodeurs pour les 2 bits de poids faible. $1+4=5$.""",
      tol=0, notions=["Décodeur"])

e.q("e4", r"""Multiplexeur 4 → 1 (schéma). Les bits de sélection valent $s_1s_0=10$. Que vaut $S$ ?""",
    [r"$A_2$", r"$A_1$", r"$A_0$", r"$A_2+A_1$"],
    0, r"""Le numéro binaire $s_1s_0=10_2=2$ sélectionne l'entrée $A_2$ : $S=\sum_i m_i(s_1,s_0)A_i=\bar s_1\bar s_0A_0+\bar s_1s_0A_1+s_1\bar s_0A_2+s_1s_0A_3$, et seul $s_1\bar s_0$ vaut 1.""",
    ["Multiplexeur"], figure=FIG_MUX)

e.num("e5", r"""Combien de bits de sélection faut-il pour un multiplexeur à 32 entrées ?""",
      5, r"""$2^5=32$ : 5 bits de sélection.""",
      tol=0, notions=["Multiplexeur"])

e.q("e6", r"""Additionneur complet avec $a_i=1$, $b_i=1$, $r_{i-1}=1$. Que valent $s_i$ et $r_i$ ?""",
    [r"$s_i=1$, $r_i=1$", r"$s_i=0$, $r_i=1$", r"$s_i=1$, $r_i=0$", r"$s_i=0$, $r_i=0$"],
    0, r"""$1+1+1=3=11_2$ : somme 1, retenue 1. Avec les formules : $s_i=1\oplus1\oplus1=1$ ; $r_i=1\cdot1+1\cdot(1\oplus1)=1$.""",
    ["Additionneur"], figure=FIG_ADD)

e.num("e7", r"""Additionneur 4 bits à propagation de retenue. Chaque porte a un retard de 2 ns et chaque cellule ajoute environ 2 couches de portes sur le chemin de la retenue. Au bout de combien de temps (en ns) la dernière retenue $r_3$ est-elle stable ?""",
      16, r"""Chemin critique : la retenue traverse les 4 cellules, 2 couches chacune : $4\times2\times2\ \mathrm{ns}=16$ ns. Pour 32 bits, ce serait 128 ns, d'où l'intérêt de l'anticipation de retenue.""",
      unite="ns", tol=0, notions=["Retards", "Additionneur"])

e.q("e8", r"""Circuit $F=AB+\bar AC$ (schéma) avec $B=C=1$ ; l'inverseur a un retard $\tau$, les autres portes sont idéales. Que se passe-t-il quand $A$ passe de 1 à 0 ?""",
    [r"$F$ présente une impulsion parasite à 0 de durée $\tau$ (aléa statique)", r"$F$ reste à 1 sans perturbation",
     r"$F$ passe définitivement à 0", r"$F$ oscille indéfiniment"],
    0, r"""Logiquement $F=A+\bar A=1$ en permanence. Mais quand $A$ tombe, $AB$ tombe **immédiatement** alors que $\bar A$ ne monte qu'après $\tau$ : pendant $\tau$, les deux termes valent 0 et $F$ aussi. C'est un **aléa statique** (la sortie devait rester constante et change deux fois). Voir le chronogramme de la correction.""",
    ["Aléas"], figure=FIG_ALEA, fig_expl=FIG_ALEA_T)

e.q("e9", r"""Comment supprimer l'aléa statique de $F=AB+\bar AC$ ?""",
    [r"Ajouter le terme de consensus $BC$ : $F=AB+\bar AC+BC$", r"Ajouter un inverseur sur $F$", r"Supprimer le terme $\bar AC$", r"Remplacer le OU par un XOR"],
    0, r"""Quand $B=C=1$, le terme $BC$ vaut 1 indépendamment de $A$ et maintient $F=1$ pendant la transition. La fonction logique est inchangée ($AB+\bar AC+BC=AB+\bar AC$ par le théorème du consensus), seul le transitoire est corrigé. En synchrone, on ne s'en soucie généralement pas.""",
    ["Aléas"])

e.q("e10", r"""Comparateur 2 bits : $X=x_1x_0$, $Y=y_1y_0$. Quelle expression vaut 1 si et seulement si $X>Y$ ?""",
    [r"$x_1\bar y_1+x_0\bar y_0(x_1+\bar y_1)$", r"$x_1\bar y_1+x_0\bar y_0$", r"$x_1y_1+x_0y_0$", r"$(x_1\oplus y_1)(x_0\oplus y_0)$"],
    0, r"""$X>Y$ si $x_1>y_1$ (terme $x_1\bar y_1$), ou si $x_1=y_1$ et $x_0>y_0$ : $(x_1\odot y_1)x_0\bar y_0$. En développant $x_1\odot y_1=x_1y_1+\bar x_1\bar y_1$ et en absorbant avec $x_1\bar y_1$, on obtient $x_0\bar y_0(x_1+\bar y_1)$.
La proposition B est fausse : pour $X=01$, $Y=10$, elle donne 1 alors que $X<Y$.""",
    ["Comparateur"])

e.num("e11", r"""Circuit $F=AB+\bar AC$ réalisé avec un inverseur (1 ns), deux ET (3 ns chacun) et un OU (4 ns). Retard du chemin critique (en ns) ?""",
      8, r"""Chemins : $A\to$ ET $\to$ OU : $3+4=7$ ns ; $A\to$ NON $\to$ ET $\to$ OU : $1+3+4=8$ ns ; $B$ ou $C\to$ ET $\to$ OU : 7 ns. Le plus long : **8 ns**. C'est aussi cette différence de 1 ns entre les deux chemins issus de $A$ qui crée l'aléa.""",
      unite="ns", tol=0, notions=["Retards", "Chemin critique"])
