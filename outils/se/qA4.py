from commun import Fichier

F = Fichier("SE_A4_Comparateurs_trigger", "a4", "A4 — AOP en saturation : comparateurs et trigger de Schmitt", page=13)

FIG_A = r"""
\begin{circuitikz}
\draw (0,0) node[op amp,noinv input up](A){};
\draw (A.+) -- ++(-0.6,0) coordinate(p) to[R,l_=$R_1$] ++(-1.8,0) -- ++(0,-1.3) node[ground]{};
\draw (p) -- ++(0,0.9) coordinate(t) to[R,l=$R_2$] (t -| A.out) -- (A.out);
\draw (A.-) to[short,-o] ++(-0.9,0) node[left]{$V_{\mathrm{in}}$};
\draw (A.out) to[short,*-o] ++(0.5,0) node[right]{$V_{\mathrm{out}}$};
\end{circuitikz}
"""
FIG_B = r"""
\begin{circuitikz}
\draw (0,0) node[op amp](B){};
\draw (B.+) -- ++(-0.6,0) coordinate(p) to[R,l=$R_1$,-o] ++(-1.6,0) node[left]{$V_{\mathrm{in}}$};
\draw (p) -- ++(0,-0.9) coordinate(t) to[R,l_=$R_2$] (t -| B.out) -- (B.out);
\draw (B.-) -- ++(-0.4,0) node[ground]{};
\draw (B.out) to[short,*-o] ++(0.5,0) node[right]{$V_{\mathrm{out}}$};
\end{circuitikz}
"""
FIG_CYCLE = r"""
\begin{tikzpicture}[scale=0.9,>={Stealth},font=\footnotesize]
\draw[->] (-3,0) -- (3,0) node[right]{$V_{\mathrm{in}}$};
\draw[->] (0,-1.8) -- (0,1.8) node[above]{$V_{\mathrm{out}}$};
\draw[thick] (-2.8,1.2) -- (0.8,1.2) -- (0.8,-1.2) -- (2.8,-1.2);
\draw[thick] (2.8,-1.2) -- (-0.8,-1.2) -- (-0.8,1.2);
\draw[->,thick] (0.8,0.6) -- (0.8,0.1); \draw[->,thick] (-0.8,-0.6) -- (-0.8,-0.1);
\draw[->] (-2,1.2) -- (-1.5,1.2); \draw[->] (2,-1.2) -- (1.5,-1.2);
\node[below right] at (0.8,0) {$V_{\mathrm{th}+}$}; \node[above left] at (-0.8,0) {$V_{\mathrm{th}-}$};
\node[left] at (0,1.45) {$+\Vsat$}; \node[right] at (0,-1.45) {$-\Vsat$};
\end{tikzpicture}
"""
FIG_REF = r"""
\begin{circuitikz}
\draw (0,0) node[op amp,noinv input up](A){};
\draw (A.+) -- ++(-0.6,0) coordinate(p) to[R,l_=$R_1$] ++(-1.8,0) coordinate(r);
\draw (r) to[battery1,l_=$V_{\mathrm{ref}}$,invert] ++(0,-1.5) node[ground]{};
\draw (p) -- ++(0,0.9) coordinate(t) to[R,l=$R_2$] (t -| A.out) -- (A.out);
\draw (A.-) to[short,-o] ++(-0.9,0) node[left]{$V_{\mathrm{in}}$};
\draw (A.out) to[short,*-o] ++(0.5,0) node[right]{$V_{\mathrm{out}}$};
\end{circuitikz}
"""

c = F.chapitre("cours", "Questions de cours")

c.q("c1", r"""Un AOP idéal est utilisé **sans rétroaction** (comparateur) : $V^+=1\ \mathrm{V}$ (référence) et $V^-=v_e$. Que vaut la sortie ?""",
    [r"$+V_{\mathrm{sat}}$ si $v_e<1$ V, $-V_{\mathrm{sat}}$ si $v_e>1$ V", r"$+V_{\mathrm{sat}}$ si $v_e>1$ V, $-V_{\mathrm{sat}}$ si $v_e<1$ V",
     r"$v_s=v_e-1$", r"$v_s=0$ puisque $V^+=V^-$"],
    0, r"""Sans contre-réaction, le gain infini fait saturer la sortie : $v_s=+V_{\mathrm{sat}}$ si $V^+>V^-$, $-V_{\mathrm{sat}}$ si $V^+<V^-$. Ici $V^+-V^-=1-v_e$ : sortie haute tant que $v_e<1$ V.
On ne peut **pas** écrire $V^+=V^-$, qui n'est valable qu'en régime linéaire.""",
    ["Comparateur", "Saturation"])

c.q("c2", r"""Quel est l'intérêt d'un **trigger de Schmitt** par rapport à un comparateur simple ?""",
    [r"Il ignore un bruit d'amplitude inférieure à la demi-largeur d'hystérésis", r"Il bascule une seule fois par passage d'un signal lent bruité",
     r"Il fonctionne en régime linéaire", r"Il a un seul seuil, plus précis"],
    [0, 1], r"""Un comparateur simple, attaqué par un signal lent et bruité, bascule plusieurs fois (rebonds) chaque fois que le signal traverse le seuil. Le trigger a **deux seuils** : une fois basculé, il faut que l'entrée revienne de toute la largeur de l'hystérésis pour qu'il rebascule. Un bruit plus petit que cet écart (demi-largeur de part et d'autre du milieu) est ignoré.
Il reste en saturation (réaction positive) ; c'est un système **à mémoire**.""",
    ["Trigger de Schmitt", "Hystérésis"], multiple=True)

c.q("c3", r"""Trigger **inverseur** (schéma (a)) : $V_{\mathrm{in}}$ sur l'entrée −, $R_1$ de + à la masse, $R_2$ de la sortie à +. Quels sont les seuils ($\pm V_{\mathrm{sat}}$ symétriques) ?""",
    [r"$\pm\dfrac{R_1}{R_1+R_2}V_{\mathrm{sat}}$", r"$\pm\dfrac{R_1}{R_2}V_{\mathrm{sat}}$", r"$\pm\dfrac{R_2}{R_1}V_{\mathrm{sat}}$", r"$\pm V_{\mathrm{sat}}$"],
    0, r"""$V^+$ est fixé par le pont diviseur sur la sortie : $V^+=\frac{R_1}{R_1+R_2}V_{\mathrm{out}}$. Si $V_{\mathrm{out}}=+V_{\mathrm{sat}}$, la sortie reste haute tant que $V_{\mathrm{in}}=V^-<V^+$, et bascule quand $V_{\mathrm{in}}$ dépasse $\frac{R_1}{R_1+R_2}V_{\mathrm{sat}}$. Symétriquement pour l'autre état.
$\pm\frac{R_1}{R_2}V_{\mathrm{sat}}$ est le résultat du montage **non inverseur** (b) : à ne pas confondre.""",
    ["Trigger de Schmitt"], figure=FIG_A)

c.q("c4", r"""Trigger **non inverseur** (schéma (b)) : $V_{\mathrm{in}}$ arrive sur + par $R_1$, $R_2$ relie la sortie à +, l'entrée − est à la masse. Quels sont les seuils ?""",
    [r"$\pm\dfrac{R_1}{R_2}V_{\mathrm{sat}}$", r"$\pm\dfrac{R_1}{R_1+R_2}V_{\mathrm{sat}}$", r"$\pm\dfrac{R_2}{R_1+R_2}V_{\mathrm{sat}}$", r"$0$ V"],
    0, r"""Millman en $V^+$ : $V^+=\dfrac{R_2V_{\mathrm{in}}+R_1V_{\mathrm{out}}}{R_1+R_2}$. Le basculement a lieu quand $V^+$ passe par $V^-=0$ : $R_2V_{\mathrm{in}}=-R_1V_{\mathrm{out}}$, soit $V_{\mathrm{in}}=-\frac{R_1}{R_2}V_{\mathrm{out}}$.
Sortie à $+V_{\mathrm{sat}}$ : bascule vers le bas pour $V_{\mathrm{in}}<-\frac{R_1}{R_2}V_{\mathrm{sat}}$ ; sortie à $-V_{\mathrm{sat}}$ : bascule vers le haut pour $V_{\mathrm{in}}>+\frac{R_1}{R_2}V_{\mathrm{sat}}$.""",
    ["Trigger de Schmitt"], figure=FIG_B)

c.q("c5", r"""Le cycle d'hystérésis ci-dessous est parcouru dans le sens des flèches. De quel montage s'agit-il et que se passe-t-il quand $V_{\mathrm{in}}$ **croît** au-delà de $V_{\mathrm{th}+}$ ?""",
    [r"Trigger inverseur : la sortie passe de $+V_{\mathrm{sat}}$ à $-V_{\mathrm{sat}}$", r"Trigger inverseur : la sortie passe de $-V_{\mathrm{sat}}$ à $+V_{\mathrm{sat}}$",
     r"Trigger non inverseur : la sortie passe de $-V_{\mathrm{sat}}$ à $+V_{\mathrm{sat}}$", r"Comparateur simple : la sortie s'annule"],
    0, r"""Pour $V_{\mathrm{in}}$ très négatif la sortie est haute, pour $V_{\mathrm{in}}$ très positif elle est basse : la caractéristique est **décroissante**, c'est un trigger **inverseur** (entrée sur −). En montant, la sortie reste à $+V_{\mathrm{sat}}$ jusqu'à $V_{\mathrm{th}+}$ puis chute à $-V_{\mathrm{sat}}$ ; en redescendant elle ne remonte qu'en $V_{\mathrm{th}-}$.
Sans les flèches, un cycle d'hystérésis est incomplet.""",
    ["Hystérésis", "Trigger de Schmitt"], figure=FIG_CYCLE)

c.q("c6", r"""Comment savoir rapidement qu'un montage à AOP est un trigger de Schmitt et non un amplificateur ?""",
    [r"La sortie est ramenée sur l'entrée + (réaction positive)", r"La sortie est ramenée sur l'entrée −",
     r"Il n'y a qu'une résistance", r"L'entrée est appliquée sur la borne −"],
    0, r"""Réaction **positive** (sortie → +) : toute variation de $v_s$ augmente $V^+-V^-$, ce qui renforce la variation : la sortie part en saturation et y reste. C'est ce qui crée la mémoire.
Piège : un non inverseur dont on a échangé les entrées + et − n'est plus un ampli mais un trigger. L'entrée appliquée sur − ne suffit pas à conclure (l'inverseur aussi a son entrée sur −).""",
    ["Régime de l'AOP", "Trigger de Schmitt"])

e = F.chapitre("exos", "Exercices", page=14)

e.num("e1", r"""Trigger inverseur (schéma) : $R_1=10\ \mathrm{k\Omega}$, $R_2=40\ \mathrm{k\Omega}$, $V_{\mathrm{sat}}=10\ \mathrm{V}$. Seuil haut $V_{\mathrm{th}+}$ (en V) ?""",
      2, r"""$V_{\mathrm{th}+}=\dfrac{R_1}{R_1+R_2}V_{\mathrm{sat}}=\dfrac{10}{50}\times10=2$ V (et $V_{\mathrm{th}-}=-2$ V).
Un bruit de $\pm1$ V autour de 0 ne fait plus basculer la sortie.""",
      unite="V", tol=0.02, notions=["Trigger de Schmitt"], figure=FIG_A)

e.num("e2", r"""Trigger non inverseur (schéma) : $R_1=10\ \mathrm{k\Omega}$, $R_2=50\ \mathrm{k\Omega}$, $V_{\mathrm{sat}}=12\ \mathrm{V}$. Seuil haut (en V) ?""",
      2.4, r"""Seuils $\pm\dfrac{R_1}{R_2}V_{\mathrm{sat}}=\pm\dfrac{10}{50}\times12=\pm2{,}4$ V.
Attention à ne pas utiliser $\frac{R_1}{R_1+R_2}$ (qui donnerait 2 V) : ce rapport est celui du trigger inverseur.""",
      unite="V", tol=0.02, notions=["Trigger de Schmitt"], figure=FIG_B)

e.num("e3", r"""Trigger inverseur avec $R_1=1\ \mathrm{k\Omega}$, $R_2=9\ \mathrm{k\Omega}$, $V_{\mathrm{sat}}=13\ \mathrm{V}$. Largeur de l'hystérésis $V_{\mathrm{th}+}-V_{\mathrm{th}-}$ (en V) ?""",
      2.6, r"""$V_{\mathrm{th}\pm}=\pm\frac{1}{10}\times13=\pm1{,}3$ V. Largeur : $1{,}3-(-1{,}3)=2{,}6$ V.""",
      unite="V", tol=0.02, notions=["Hystérésis"], figure=FIG_A)

e.num("e4", r"""Trigger non inverseur (schéma), AOP alimenté en $\pm2{,}5\ \mathrm{V}$ ($V_{\mathrm{sat}}\approx2{,}5$ V). On veut éliminer les trépidations d'amplitude inférieure à $\pm0{,}2\ \mathrm{mV}$ autour de 0. Avec $R_2=1\ \mathrm{M\Omega}$, quelle valeur de $R_1$ (en Ω) faut-il ?""",
      80, r"""Il faut des seuils $\pm\frac{R_1}{R_2}V_{\mathrm{sat}}=\pm0{,}2$ mV, soit $\dfrac{R_1}{R_2}=\dfrac{0{,}2\cdot10^{-3}}{2{,}5}=8\cdot10^{-5}$.
Avec $R_2=1$ MΩ : $R_1=80\ \Omega$ (annale 2018).""",
      unite="Ω", tol_rel=0.02, notions=["Trigger de Schmitt", "Hystérésis"], figure=FIG_B)

e.q("e5", r"""Trigger inverseur (schéma (a)) alimenté en **simple alimentation** : la sortie vaut $V_H=5\ \mathrm{V}$ ou $V_L=0\ \mathrm{V}$. Avec $R_1=R_2$, quels sont les seuils ?""",
    [r"$2{,}5$ V et $0$ V", r"$\pm2{,}5$ V", r"$5$ V et $0$ V", r"$2{,}5$ V et $-2{,}5$ V"],
    0, r"""Avec des saturations dissymétriques, on remplace $\pm V_{\mathrm{sat}}$ par $V_H$ et $V_L$ : $V^+=\frac{R_1}{R_1+R_2}V_{\mathrm{out}}=\frac12V_{\mathrm{out}}$.
Sortie haute : $V^+=2{,}5$ V, bascule vers le bas quand $V_{\mathrm{in}}>2{,}5$ V. Sortie basse : $V^+=0$, bascule vers le haut quand $V_{\mathrm{in}}<0$ V. Seuils : 2,5 V et 0 V.""",
    ["Trigger de Schmitt"], figure=FIG_A)

e.q("e6", r"""Trigger inverseur de seuils $\pm2\ \mathrm{V}$, sortie initialement à $+V_{\mathrm{sat}}$. L'entrée prend successivement les valeurs $0$ ; $1{,}5$ ; $2{,}5$ ; $1$ ; $-1$ ; $-2{,}5$ ; $0$ V. Combien de basculements, et quel est l'état final ?""",
    [r"2 basculements, sortie finale $+V_{\mathrm{sat}}$", r"2 basculements, sortie finale $-V_{\mathrm{sat}}$",
     r"4 basculements, sortie finale $+V_{\mathrm{sat}}$", r"1 basculement, sortie finale $-V_{\mathrm{sat}}$"],
    0, r"""Sortie haute : elle ne bascule que si $V_{\mathrm{in}}>+2$ V. À 2,5 V → **$-V_{\mathrm{sat}}$** (1er basculement).
Sortie basse : elle ne rebascule que si $V_{\mathrm{in}}<-2$ V. À 1 V et −1 V, rien ; à −2,5 V → **$+V_{\mathrm{sat}}$** (2e basculement). À 0 V, rien.
Un comparateur simple de seuil 0 aurait basculé 4 fois (à chaque changement de signe).""",
    ["Hystérésis", "Trigger de Schmitt"], melanger=False)

e.num("e7", r"""Trigger inverseur dont $R_1$ est reliée à une référence $V_{\mathrm{ref}}=1\ \mathrm{V}$ au lieu de la masse (schéma). $R_1=10\ \mathrm{k\Omega}$, $R_2=40\ \mathrm{k\Omega}$, $V_{\mathrm{sat}}=10\ \mathrm{V}$. Que vaut le seuil haut (en V) ?""",
      2.8, r"""Millman en $V^+$ : $V^+=\dfrac{R_2V_{\mathrm{ref}}+R_1V_{\mathrm{out}}}{R_1+R_2}=\dfrac{40\times1+10\,V_{\mathrm{out}}}{50}=0{,}8+0{,}2\,V_{\mathrm{out}}$.
Sortie à $+10$ V : $V^+=2{,}8$ V (seuil haut) ; sortie à $-10$ V : $V^+=-1{,}2$ V (seuil bas).
La référence **décale** le cycle (centre en 0,8 V, et non en 1 V : le centre vaut $\frac{R_2}{R_1+R_2}V_{\mathrm{ref}}$), sans changer sa largeur (4 V).""",
      unite="V", tol=0.02, notions=["Trigger de Schmitt", "Millman"], figure=FIG_REF)

e.q("e8", r"""On ajoute un bruit de $\pm0{,}3\ \mathrm{V}$ à une sinusoïde lente de 5 V d'amplitude centrée sur 0. Lequel de ces montages donne **exactement un basculement** à chaque demi-période ?""",
    [r"Un trigger de seuils $\pm0{,}5$ V", r"Un trigger de seuils $\pm4$ V", r"Un comparateur simple de seuil 0 V", r"Un trigger de seuils $\pm0{,}2$ V"],
    [0, 1], r"""Il faut que la largeur d'hystérésis dépasse l'amplitude crête à crête du bruit (0,6 V) pour qu'un rebond ne fasse pas rebasculer : $\pm0{,}5$ V (largeur 1 V) convient.
$\pm4$ V convient aussi (largeur 8 V) puisque la sinusoïde atteint ±5 V : le basculement a lieu, mais en retard (près des crêtes). $\pm0{,}2$ V (largeur 0,4 V < 0,6 V) et le comparateur simple donnent des rebonds multiples. Si les seuils dépassaient ±5 V, la sortie ne basculerait jamais.""",
    ["Hystérésis"], multiple=True)
