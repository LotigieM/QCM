from commun import Fichier

F = Fichier("SE_A2_AOP_lineaire", "a2", "A2 — AOP idéal en régime linéaire", page=5)

FIG_INV = r"""
\begin{circuitikz}
\draw (0,0) node[op amp](A){};
\draw (A.-) -- ++(-0.4,0) coordinate(n) to[R,l_=$R_1$,-o] ++(-1.8,0) node[left]{$v_e$};
\draw (n) -- ++(0,1) coordinate(t) to[R,l=$R_2$] (t -| A.out) -- (A.out);
\draw (A.+) -- ++(-0.4,0) node[ground]{};
\draw (A.out) to[short,-o] ++(0.4,0) node[right]{$v_s$};
\end{circuitikz}
"""
FIG_NINV = r"""
\begin{circuitikz}
\draw (0,0) node[op amp,noinv input up](B){};
\draw (B.+) to[short,-o] ++(-1.6,0) node[left]{$v_e$};
\draw (B.-) -- ++(-0.4,0) coordinate(n2) -- ++(0,-0.9) coordinate(g) to[R,l_=$R_1$] ++(0,-1.4) node[ground]{};
\draw (g) to[R,l_=$R_2$,*-] (g -| B.out) -- (B.out);
\draw (B.out) to[short,-o] ++(0.4,0) node[right]{$v_s$};
\end{circuitikz}
"""
FIG_DIFF = r"""
\begin{circuitikz}
\draw (0,0) node[op amp](A){};
\draw (A.-) -- ++(-0.5,0) coordinate(n) to[R,l_=$R_1$,-o] ++(-1.8,0) node[left]{$V_{\mathrm{in}1}$};
\draw (n) -- ++(0,1) coordinate(t) to[R,l=$R_f$] (t -| A.out) -- (A.out);
\draw (A.+) -- ++(-0.5,0) coordinate(p) to[R,l=$R_2$,-o] ++(-1.8,0) node[left]{$V_{\mathrm{in}2}$};
\draw (p) to[R,l=$R_g$,*-] ++(0,-1.5) node[ground]{};
\draw (A.out) to[short,-o] ++(0.5,0) node[right]{$V_{\mathrm{out}}$};
\end{circuitikz}
"""
FIG_INSTRU = r"""
\begin{circuitikz}
\draw (0,2.5) node[op amp,noinv input up](A1){};
\draw (0,-2) node[op amp](A2){};
\node[above] at (A1.up) {\scriptsize AO1}; \node[below] at (A2.down) {\scriptsize AO2};
\draw (A1.+) to[short,-o] ++(-0.8,0) node[left]{$V_{\mathrm{in}1}$};
\draw (A2.+) to[short,-o] ++(-0.8,0) node[left]{$V_{\mathrm{in}2}$};
\draw (A1.out) -- ++(0.6,0) coordinate(o1);
\draw (A2.out) -- ++(0.6,0) coordinate(o2);
\coordinate (a) at ($(o1)+(0,-1.4)$); \coordinate (b) at ($(o2)+(0,1.4)$);
\draw (o1) to[R,l=$R_1$,*-*] (a) to[R,l=$R_g$,-*] (b) to[R,l=$R_1$,-*] (o2);
\draw (A1.-) -- ++(-0.3,0) |- (a);
\draw (A2.-) -- ++(-0.3,0) |- (b);
\draw (7,0.25) node[op amp](A3){}; \node[above] at (A3.up) {\scriptsize AO3};
\coordinate (c) at ($(o1 -| A3.-)+(-0.6,0)$); \coordinate (e) at ($(o2 -| A3.-)+(-0.6,0)$);
\draw (o1) to[R,l=$R_2$] (c) -- (c |- A3.-) -- (A3.-);
\coordinate (d) at ($(c)+(0,-0.8)$);
\draw (d) to[short,*-] ($(d)+(0.4,0)$) to[R,l=$R_3$] (d -| A3.out) -- (A3.out);
\draw (o2) to[R,l_=$R_2$] (e) -- (e |- A3.+) -- (A3.+);
\draw (e) to[R,l_=$R_3$,*-] ($(e)+(1.6,0)$) node[ground]{};
\draw (A3.out) to[short,*-o] ++(0.6,0) node[right]{$V_{\mathrm{out}}$};
\end{circuitikz}
"""
FIG_SOMME = r"""
\begin{circuitikz}
\draw (0,0) node[op amp](B){};
\draw (B.-) -- ++(-0.6,0) coordinate(m);
\draw (m) -- ++(0,0.3) to[R,l_=$R_a$,-o] ++(-1.8,0) node[left]{$e_a$};
\draw (m) to[short,*-] ++(0,-0.5) to[R,l=$R_b$,-o] ++(-1.8,0) node[left]{$e_b$};
\draw (m) ++(0,0.3) -- ++(0,0.9) coordinate(t) to[R,l=$R_c$] (t -| B.out) -- (B.out);
\draw (B.+) -- ++(-0.3,0) -- ++(0,-0.5) node[ground]{};
\draw (B.out) to[short,-o] ++(0.4,0) node[right]{$e_c$};
\end{circuitikz}
"""
FIG_SOMME3 = r"""
\begin{circuitikz}
\draw (0,0) node[op amp,noinv input up](S){};
\draw (S.+) -- ++(-0.7,0) coordinate(p);
\draw (p) -- ++(0,0.7) to[R,l_=$R_3$,-o] ++(-1.7,0) node[left]{$e_1$};
\draw (p) to[R,l_=$R_4$,*-o] ++(-1.7,0) node[left]{$e_2$};
\draw (p) -- ++(0,-0.7) to[R,l=$R_5$,-o] ++(-1.7,0) node[left]{$e_3$};
\draw (S.-) -- ++(-0.3,0) -- ++(0,-1.5) coordinate(g) to[R,l_=$R_7$] ++(0,-1.2) node[ground]{};
\draw (g) to[R,l_=$R_6$,*-] (g -| S.out) -- (S.out);
\draw (S.out) to[short,-o] ++(0.4,0) node[right]{$s_1$};
\end{circuitikz}
"""
FIG_PONT = r"""
\begin{circuitikz}
\draw (0,2) node[left]{$+V_A$} to[R,l=$R_1$,o-] (2,2) coordinate(n) to[R,l=$R_2$,-o] (4,2) node[right]{$-V_A$};
\draw (n) to[short,*-] (2,1.2) coordinate(q);
\draw (3.4,0.2) node[op amp,noinv input up](F){};
\draw (q) |- (F.+);
\draw (F.-) -- ++(-0.3,0) -- ++(0,-0.7) -| (F.out);
\draw (F.out) to[short,-o] ++(0.4,0) node[right]{$V_0$};
\end{circuitikz}
"""
FIG_INTEG = r"""
\begin{circuitikz}
\draw (0,0) node[op amp](A){};
\draw (A.-) -- ++(-0.4,0) coordinate(n) to[R,l_=$R$,-o] ++(-1.8,0) node[left]{$v_e$};
\draw (n) -- ++(0,1) coordinate(t) to[C,l=$C$] (t -| A.out) -- (A.out);
\draw (A.+) -- ++(-0.4,0) node[ground]{};
\draw (A.out) to[short,-o] ++(0.4,0) node[right]{$v_s$};
\end{circuitikz}
"""
FIG_VI = r"""
\begin{circuitikz}
\draw (0,0) node[op amp](A){};
\draw (A.-) -- ++(-0.4,0) coordinate(n) to[R,l_=$R_1$,-o] ++(-1.8,0) node[left]{$v_e$};
\draw (n) -- ++(0,1) coordinate(t) to[R,l=$R_L$,i=$i_L$] (t -| A.out) -- (A.out);
\draw (A.+) -- ++(-0.4,0) node[ground]{};
\draw (A.out) to[short,-o] ++(0.4,0) node[right]{$v_s$};
\end{circuitikz}
"""
FIG_MIXTE = r"""
\begin{circuitikz}
\draw (0,0) node[op amp](A){};
\draw (A.-) -- ++(-0.4,0) coordinate(n) to[R,l_=$R_1$,-o] ++(-1.8,0) node[left]{$v_1$};
\draw (n) -- ++(0,1) coordinate(t) to[R,l=$R_2$] (t -| A.out) -- (A.out);
\draw (A.+) to[short,-o] ++(-2.2,0) node[left]{$v_2$};
\draw (A.out) to[short,-o] ++(0.4,0) node[right]{$v_s$};
\end{circuitikz}
"""
FIG_REGIMES = r"""
\begin{circuitikz}[scale=0.8,transform shape]
\draw (0,0) node[op amp](A){};
\draw (A.-) -- ++(-0.4,0) coordinate(n) to[R,-o] ++(-1.4,0);
\draw (n) -- ++(0,1) coordinate(t) to[R] (t -| A.out) -- (A.out);
\draw (A.+) -- ++(-0.4,0) node[ground]{};
\draw (A.out) to[short,-o] ++(0.4,0);
\node at (-0.3,-1.6) {(1)};
\begin{scope}[xshift=5cm]
\draw (0,0) node[op amp,noinv input up](B){};
\draw (B.+) -- ++(-0.5,0) coordinate(p) to[R] ++(-1.4,0) -- ++(0,-1.2) node[ground]{};
\draw (p) -- ++(0,0.9) coordinate(t) to[R] (t -| B.out) -- (B.out);
\draw (B.-) to[short,-o] ++(-0.8,0);
\draw (B.out) to[short,-o] ++(0.4,0);
\node at (-0.3,-1.6) {(2)};
\end{scope}
\begin{scope}[xshift=10cm]
\draw (0,0) node[op amp](C){};
\draw (C.-) to[short,-o] ++(-1.4,0);
\draw (C.+) to[short,-o] ++(-1.4,0);
\draw (C.out) to[short,-o] ++(0.4,0);
\node at (-0.3,-1.6) {(3)};
\end{scope}
\end{circuitikz}
"""

c = F.chapitre("cours", "Questions de cours")

c.q("c1", r"""Parmi les trois montages ci-dessous (AOP supposés idéaux), lesquels fonctionnent a priori en **régime linéaire** ?""",
    ["(1) seulement", "(2) seulement", "(1) et (2)", "(3) seulement", "(1), (2) et (3)"],
    0, r"""On regarde **où revient la sortie** :
- (1) : la sortie revient sur l'entrée **−** par une résistance : contre-réaction (réaction négative) $\Rightarrow$ régime linéaire, $V^+=V^-$.
- (2) : la sortie revient sur l'entrée **+** : réaction positive $\Rightarrow$ saturation (c'est un trigger de Schmitt).
- (3) : aucune rétroaction (boucle ouverte) $\Rightarrow$ comparateur, saturation.
On choisit **toujours le régime d'abord** : écrire $V^+=V^-$ dans les cas (2) ou (3) donne un résultat faux.""",
    ["Régime de l'AOP"], figure=FIG_REGIMES, melanger=False)

c.q("c2", r"""Quelles propriétés de l'AOP **idéal** sont vraies ?""",
    [r"$i^+=i^-=0$ quel que soit le régime", r"Impédance de sortie nulle", r"$V^+=V^-$ quel que soit le régime",
     r"Gain en boucle ouverte $A_v$ infini", r"Sa sortie ne peut pas fournir de courant"],
    [0, 1, 3], r"""AOP idéal : $A_v=\infty$, $Z_e=\infty$ donc $i^+=i^-=0$ (toujours), $Z_s=0$, bande passante illimitée.
$V^+=V^-$ (« court-circuit virtuel ») n'est **vrai qu'en régime linéaire** : c'est la conséquence de $A_v=\infty$ avec une sortie finie. En saturation, $v_s=\pm V_{\mathrm{sat}}$ et $V^+\neq V^-$.
La sortie, au contraire, **fournit tout le courant nécessaire** (source de tension idéale) : c'est pour cela qu'on n'écrit jamais la loi des nœuds au nœud de sortie.""",
    ["AOP idéal"], multiple=True)

c.q("c3", r"""Pourquoi ne faut-il **jamais** écrire la loi des nœuds au nœud de sortie d'un AOP ?""",
    [r"Parce que la sortie de l'AOP fournit un courant inconnu, imposé par le reste du circuit",
     r"Parce que le courant de sortie est nul", r"Parce que la tension de sortie est nulle",
     r"Parce que la loi des nœuds ne s'applique pas en régime sinusoïdal"],
    0, r"""La sortie d'un AOP est une source de tension (commandée) : elle débite **le courant qu'il faut** pour imposer $v_s$. Ce courant est une inconnue supplémentaire ; écrire la loi des nœuds en sortie en l'oubliant donne une équation fausse.
On écrit les lois des nœuds en $V^-$ et en $V^+$, où l'on sait que $i^\pm=0$.""",
    ["AOP idéal", "Méthode"])

c.q("c4", r"""On applique le **théorème de superposition** à un montage à AOP à deux entrées $v_1$ et $v_2$ (sources de tension). Quand on calcule la contribution de $v_1$, que devient $v_2$ ?""",
    [r"Un fil relié à la masse (court-circuit)", r"Un circuit ouvert", r"Une résistance égale à $R_2$", r"On garde $v_2$ mais on met $v_1$ à la masse"],
    0, r"""Éteindre une source de **tension** revient à imposer 0 V à ses bornes : on la remplace par un **fil à la masse**. (Une source de courant éteinte devient un circuit ouvert.)
La superposition s'applique car le montage est linéaire (AOP en régime linéaire). On réutilise ensuite les gains connus : inverseur pour l'entrée sur −, non inverseur pour l'entrée sur +.""",
    ["Superposition"])

c.q("c5", r"""À quoi sert principalement un **montage suiveur** ($v_s=v_e$) ?""",
    [r"Adapter les impédances : il présente $Z_e=\infty$ et $Z_s=0$", r"Amplifier la tension d'un facteur 2",
     r"Inverser le signe de la tension", r"Filtrer les hautes fréquences"],
    0, r"""Un gain de 1 semble inutile, mais le suiveur ne consomme aucun courant à l'entrée ($Z_e=\infty$) et impose sa tension quelle que soit la charge ($Z_s=0$). Il permet de lire une source à forte impédance interne (pont diviseur, capteur) sans la perturber : c'est un **adaptateur d'impédance** (ou « tampon », *buffer*).""",
    ["Suiveur", "Impédance d'entrée"])

c.q("c6", r"""Montage non inverseur (schéma) : AOP idéal, $R_1$ entre l'entrée − et la masse, $R_2$ entre la sortie et l'entrée −. Quel est son gain ?""",
    [r"$1+\dfrac{R_2}{R_1}$", r"$-\dfrac{R_2}{R_1}$", r"$\dfrac{R_2}{R_1}$", r"$1+\dfrac{R_1}{R_2}$"],
    0, r"""Régime linéaire (contre-réaction sur −) : $V^-=V^+=v_e$. Pont diviseur sur la sortie (aucun courant n'entre dans −) :
$$V^-=\frac{R_1}{R_1+R_2}v_s\ \Rightarrow\ v_s=\Big(1+\frac{R_2}{R_1}\Big)v_e$$
Le gain est toujours $\geq1$ et positif ; $Z_e=\infty$.""",
    ["Non inverseur"], figure=FIG_NINV)

c.q("c7", r"""Intégrateur inverseur (schéma, AOP idéal). Quelle est sa fonction de transfert et la pente de son diagramme de Bode en gain ?""",
    [r"$H=-\dfrac{1}{RCp}$, pente $-20$ dB/décade", r"$H=-RCp$, pente $+20$ dB/décade",
     r"$H=-\dfrac{1}{1+RCp}$, pente $-20$ dB/décade au-delà de $1/RC$", r"$H=\dfrac{1}{RCp}$, pente $-40$ dB/décade"],
    0, r"""C'est l'inverseur généralisé $-Z_2/Z_1$ avec $Z_1=R$ et $Z_2=\frac{1}{Cp}$ : $H=-\dfrac{1}{RCp}$, soit $v_s(t)=-\dfrac{1}{RC}\displaystyle\int v_e\,\mathrm{d}t$.
$|H(j\omega)|=\frac{1}{RC\omega}$ : droite de pente $-20$ dB/décade, qui coupe 0 dB en $\omega=1/RC$. (Avec une résistance en parallèle sur $C$, on obtiendrait le passe-bas $-\frac{R_2/R_1}{1+R_2Cp}$ de la proposition C.)""",
    ["Intégrateur"], figure=FIG_INTEG)

c.q("c8", r"""Avec le théorème de **Millman**, quelle est la tension $V^+$ d'un nœud relié à trois sources $e_1,e_2,e_3$ par des résistances $R_3,R_4,R_5$ (aucun courant n'entre dans l'AOP) ?""",
    [r"$V^+=\dfrac{e_1/R_3+e_2/R_4+e_3/R_5}{1/R_3+1/R_4+1/R_5}$", r"$V^+=\dfrac{e_1R_3+e_2R_4+e_3R_5}{R_3+R_4+R_5}$",
     r"$V^+=\dfrac{e_1+e_2+e_3}{3}$ toujours", r"$V^+=R_3e_1+R_4e_2+R_5e_3$"],
    0, r"""Millman = loi des nœuds écrite avec les potentiels : $\sum_k\frac{e_k-V^+}{R_k}=0\Rightarrow V^+=\dfrac{\sum e_k/R_k}{\sum 1/R_k}$ (moyenne des tensions pondérée par les **conductances**).
La moyenne simple $\frac{e_1+e_2+e_3}{3}$ n'est obtenue que si les trois résistances sont égales. La formule B pondère par les résistances : c'est l'erreur classique.""",
    ["Millman"])

e = F.chapitre("exos", "Exercices", page=6)

e.num("e1", r"""Montage inverseur (schéma) : $R_1=2{,}2\ \mathrm{k\Omega}$, $R_2=47\ \mathrm{k\Omega}$, $v_e=0{,}20\ \mathrm{V}$ continu, AOP idéal alimenté en $\pm15$ V ($V_{\mathrm{sat}}=14$ V). Que vaut $v_s$ (en V) ?""",
      -4.273, r"""Masse virtuelle ($V^-=V^+=0$), loi des nœuds en $V^-$ : $\dfrac{v_e}{R_1}+\dfrac{v_s}{R_2}=0\Rightarrow v_s=-\dfrac{R_2}{R_1}v_e=-\dfrac{47}{2{,}2}\times0{,}2\approx-4{,}27\ \mathrm{V}$.
$|v_s|<V_{\mathrm{sat}}$ : l'hypothèse de régime linéaire est cohérente.""",
      unite="V", tol_rel=0.01, notions=["Inverseur"], figure=FIG_INV)

e.num("e2", r"""Montage non inverseur (schéma) : $R_1=1\ \mathrm{k\Omega}$, $R_2=10\ \mathrm{k\Omega}$, $v_e=1{,}5\ \mathrm{V}$ continu. L'AOP est alimenté en $\pm12$ V et sature à $\pm11$ V. Que vaut $v_s$ (en V) ?""",
      11, r"""Le calcul linéaire donnerait $v_s=\big(1+\frac{10}{1}\big)\times1{,}5=16{,}5\ \mathrm{V}$, **impossible** puisque la sortie ne peut pas dépasser $+V_{\mathrm{sat}}=11$ V.
L'AOP sature : $v_s=+11\ \mathrm{V}$, et alors $V^-=\frac{1}{11}\times11=1\ \mathrm{V}\neq V^+=1{,}5\ \mathrm{V}$. Dernière étape de la méthode : **toujours vérifier** que $|v_s|\le V_{\mathrm{sat}}$.""",
      unite="V", tol=0.05, notions=["Non inverseur", "Saturation"], figure=FIG_NINV)

e.num("e3", r"""Montage différentiel (schéma) avec $R_1=R_2=10\ \mathrm{k\Omega}$ et $R_f=R_g=47\ \mathrm{k\Omega}$, AOP idéal. Pour $V_{\mathrm{in}1}=0{,}30\ \mathrm{V}$ et $V_{\mathrm{in}2}=0{,}50\ \mathrm{V}$, que vaut $V_{\mathrm{out}}$ (en V) ?""",
      0.94, r"""Superposition : $V_{\mathrm{in}2}=0$ donne l'inverseur $-\frac{R_f}{R_1}V_{\mathrm{in}1}$ ; $V_{\mathrm{in}1}=0$ donne le pont $\frac{R_g}{R_g+R_2}$ suivi du non inverseur $1+\frac{R_f}{R_1}$ :
$$V_{\mathrm{out}}=-\frac{R_f}{R_1}V_{\mathrm{in}1}+\Big(1+\frac{R_f}{R_1}\Big)\frac{R_g}{R_g+R_2}V_{\mathrm{in}2}$$
Ici $\frac{R_f}{R_1}=\frac{R_g}{R_2}=4{,}7$ : le montage est équilibré et $V_{\mathrm{out}}=4{,}7\,(V_{\mathrm{in}2}-V_{\mathrm{in}1})=4{,}7\times0{,}2=0{,}94\ \mathrm{V}$.""",
      unite="V", tol_rel=0.01, notions=["Différentiel", "Superposition"], figure=FIG_DIFF)

e.q("e4", r"""Même montage différentiel, mais avec $R_1=R_2=R_g=10\ \mathrm{k\Omega}$ et $R_f=20\ \mathrm{k\Omega}$. Quelle est l'expression de $V_{\mathrm{out}}$ ?""",
    [r"$V_{\mathrm{out}}=-2V_{\mathrm{in}1}+1{,}5V_{\mathrm{in}2}$", r"$V_{\mathrm{out}}=2(V_{\mathrm{in}2}-V_{\mathrm{in}1})$",
     r"$V_{\mathrm{out}}=-2V_{\mathrm{in}1}+3V_{\mathrm{in}2}$", r"$V_{\mathrm{out}}=-2V_{\mathrm{in}1}+V_{\mathrm{in}2}$"],
    0, r"""Coefficient de $V_{\mathrm{in}1}$ : $-\frac{R_f}{R_1}=-2$. Coefficient de $V_{\mathrm{in}2}$ : $\big(1+\frac{R_f}{R_1}\big)\frac{R_g}{R_g+R_2}=3\times\frac12=1{,}5$.
Les coefficients ne sont pas opposés car $\frac{R_f}{R_1}=2\neq\frac{R_g}{R_2}=1$ : ce n'est **pas** un vrai soustracteur (il amplifie aussi le mode commun). La proposition C oublie le pont diviseur $R_2,R_g$ sur l'entrée +.""",
    ["Différentiel", "Superposition"], figure=FIG_DIFF)

e.q("e5", r"""Montage différentiel (schéma), AOP idéal. Quelles sont les impédances d'entrée vues par chaque source, l'autre étant éteinte ?""",
    [r"$Z_{\mathrm{in}1}=R_1$", r"$Z_{\mathrm{in}2}=R_2+R_g$", r"$Z_{\mathrm{in}1}=R_1+R_f$", r"$Z_{\mathrm{in}2}=\infty$"],
    [0, 1], r"""**Entrée 1** ($V_{\mathrm{in}2}$ éteinte $\Rightarrow V^+=0$) : $V^-$ est une masse virtuelle, donc $I=\frac{V_{\mathrm{in}1}}{R_1}$ et $Z_{\mathrm{in}1}=R_1$.
**Entrée 2** : aucun courant n'entre dans la borne +, la source voit $R_2$ en série avec $R_g$ : $Z_{\mathrm{in}2}=R_2+R_g$.
Ces impédances sont **faibles et différentes** : c'est le défaut du montage, corrigé par l'amplificateur d'instrumentation.""",
    ["Différentiel", "Impédance d'entrée"], figure=FIG_DIFF, multiple=True)

e.num("e6", r"""Amplificateur d'instrumentation (schéma), résistances appariées deux à deux : $R_1=24{,}5\ \mathrm{k\Omega}$, $R_g=1\ \mathrm{k\Omega}$, $R_2=R_3=10\ \mathrm{k\Omega}$. Gain différentiel $A_d=\dfrac{V_{\mathrm{out}}}{V_{\mathrm{in}2}-V_{\mathrm{in}1}}$ ?""",
      50, r"""**AO1, AO2** linéaires : les entrées − recopient $V_{\mathrm{in}1}$ et $V_{\mathrm{in}2}$, donc $R_g$ a $V_{\mathrm{in}1}-V_{\mathrm{in}2}$ à ses bornes. Le même courant traverse $R_1,R_g,R_1$ (rien n'entre dans les AOP) :
$$V_{o2}-V_{o1}=\Big(1+\frac{2R_1}{R_g}\Big)(V_{\mathrm{in}2}-V_{\mathrm{in}1})$$
**AO3** est un différentiel équilibré : $V_{\mathrm{out}}=\frac{R_3}{R_2}(V_{o2}-V_{o1})$.
$A_d=\frac{R_3}{R_2}\big(1+\frac{2R_1}{R_g}\big)=1\times(1+49)=50$. Le gain se règle avec la seule $R_g$, et les deux entrées ont $Z_e=\infty$.""",
      tol=0.3, notions=["Instrumentation"], figure=FIG_INSTRU)

e.num("e7", r"""Sommateur inverseur (schéma) : $R_a=10\ \mathrm{k\Omega}$, $R_b=20\ \mathrm{k\Omega}$, $R_c=20\ \mathrm{k\Omega}$, $e_a=0{,}5\ \mathrm{V}$, $e_b=0{,}4\ \mathrm{V}$. Que vaut $e_c$ (en V) ?""",
      -1.4, r"""Masse virtuelle : les courants $\frac{e_a}{R_a}$ et $\frac{e_b}{R_b}$ s'additionnent et traversent $R_c$ :
$$e_c=-R_c\Big(\frac{e_a}{R_a}+\frac{e_b}{R_b}\Big)=-\big(2\times0{,}5+1\times0{,}4\big)=-1{,}4\ \mathrm{V}$$
Grâce à la masse virtuelle, les entrées n'interagissent pas (chacune voit $Z_e=R_a$ ou $R_b$).""",
      unite="V", tol_rel=0.01, notions=["Sommateur"], figure=FIG_SOMME)

e.q("e8", r"""Sommateur non inverseur à trois entrées (schéma) avec $R_3=R_4=R_5$. Quelle condition donne $s_1=e_1+e_2+e_3$, et quelle est alors l'impédance d'entrée vue par $e_1$ (les autres entrées étant court-circuitées) ?""",
    [r"$R_6=2R_7$ ; $Z_{e1}=\frac32R_3$", r"$R_6=3R_7$ ; $Z_{e1}=3R_3$", r"$R_6=R_7$ ; $Z_{e1}=R_3$", r"$R_6=2R_7$ ; $Z_{e1}=\infty$"],
    0, r"""Millman en $V^+$ avec trois résistances égales : $V^+=\frac{e_1+e_2+e_3}{3}$. Le non inverseur multiplie par $1+\frac{R_6}{R_7}$ ; il faut un gain 3, donc $R_6=2R_7$.
Vue de $e_1$ (les deux autres à la masse, rien n'entre dans la borne +) : $R_3$ en série avec $R_4\parallel R_5=\frac{R_3}{2}$, soit $Z_{e1}=\frac32R_3$. Ce n'est pas infini : le courant passe par les autres résistances d'entrée.""",
    ["Sommateur", "Millman", "Impédance d'entrée"], figure=FIG_SOMME3)

e.num("e9", r"""Source de tension continue (schéma) : $V_A=15\ \mathrm{V}$, $R_1=10\ \mathrm{k\Omega}$, $R_2=20\ \mathrm{k\Omega}$, AOP idéal monté en suiveur. Que vaut $V_0$ (en V) ?""",
      5, r"""Aucun courant n'entre dans la borne + : Millman au point milieu,
$$V^+=\frac{V_A/R_1-V_A/R_2}{1/R_1+1/R_2}=V_A\frac{R_2-R_1}{R_1+R_2}=15\times\frac{10}{30}=5\ \mathrm{V}$$
Le suiveur recopie cette tension avec $Z_s=0$ : $V_0=5$ V quelle que soit la charge (sans lui, la charge modifierait le pont).""",
      unite="V", tol_rel=0.01, notions=["Suiveur", "Millman"], figure=FIG_PONT)

e.num("e10", r"""Intégrateur (schéma) : $R=10\ \mathrm{k\Omega}$, $C=100\ \mathrm{nF}$, condensateur déchargé à $t=0$, AOP idéal saturant à $\pm12$ V. On applique $v_e=+1\ \mathrm{V}$ constant à partir de $t=0$. Au bout de combien de temps (en ms) la sortie sature-t-elle ?""",
      12, r"""Masse virtuelle : le courant $i=\frac{v_e}{R}=0{,}1$ mA charge $C$ ; $v_s=-\dfrac{1}{RC}\displaystyle\int_0^t v_e\,\mathrm{d}t=-\dfrac{t}{RC}$ avec $RC=10^4\times10^{-7}=1$ ms.
$v_s$ décroît de 1 V par ms et atteint $-12$ V à $t=12$ ms. Un intégrateur sans résistance de fuite finit toujours par saturer dès que l'entrée a une valeur moyenne non nulle.""",
      unite="ms", tol_rel=0.01, notions=["Intégrateur", "Saturation"], figure=FIG_INTEG)

e.num("e11", r"""Dans le montage ci-dessous, la charge $R_L$ est placée dans la boucle de contre-réaction. $v_e=2\ \mathrm{V}$, $R_1=1\ \mathrm{k\Omega}$, AOP idéal non saturé. Quel courant $i_L$ (en mA) traverse $R_L$, que $R_L$ vaille $500\ \Omega$ ou $2\ \mathrm{k\Omega}$ ?""",
      2, r"""Masse virtuelle : le courant dans $R_1$ vaut $\frac{v_e}{R_1}=2$ mA, et comme rien n'entre dans la borne −, ce même courant traverse $R_L$ : $i_L=2$ mA **indépendamment de $R_L$**.
C'est un **convertisseur tension → courant** (source de courant commandée, VCCS de transconductance $1/R_1$). Seule $v_s=-R_Li_L$ change (−1 V ou −4 V) ; il faut juste que $|v_s|$ reste sous $V_{\mathrm{sat}}$.""",
      unite="mA", tol_rel=0.01, notions=["Sources commandées", "Inverseur"], figure=FIG_VI)

e.num("e12", r"""Montage ci-dessous : $v_1$ arrive sur l'entrée − par $R_1=10\ \mathrm{k\Omega}$, contre-réaction $R_2=30\ \mathrm{k\Omega}$, et $v_2$ arrive **directement** sur l'entrée +. Pour $v_1=1\ \mathrm{V}$ et $v_2=0{,}5\ \mathrm{V}$, que vaut $v_s$ (en V) ?""",
      -1, r"""Superposition :
- $v_2=0$ : inverseur, $-\frac{R_2}{R_1}v_1=-3\times1=-3$ V ;
- $v_1=0$ ($R_1$ à la masse) : non inverseur, $\big(1+\frac{R_2}{R_1}\big)v_2=4\times0{,}5=2$ V.
$v_s=-3+2=-1$ V. Vérification directe : $V^-=v_2=0{,}5$ V, courant dans $R_1$ : $\frac{1-0{,}5}{10\,\mathrm{k}}=50$ µA, d'où $v_s=0{,}5-30\,\mathrm{k}\times50\,\mu\mathrm{A}=-1$ V.""",
      unite="V", tol_rel=0.01, notions=["Superposition"], figure=FIG_MIXTE)

e.q("e13", r"""Inverseur de gain $-10$ ($R_1=1\ \mathrm{k\Omega}$, $R_2=10\ \mathrm{k\Omega}$), AOP idéal. On branche en sortie une charge $R_L=100\ \Omega$. Que devient le gain $v_s/v_e$ ?""",
    [r"Il reste $-10$", r"Il devient $-10\times\dfrac{100}{100+10\,000}$", r"Il devient $-\dfrac{R_2\parallel R_L}{R_1}\approx-0{,}1$", r"Il devient nul"],
    0, r"""La sortie d'un AOP idéal est une source de tension parfaite ($Z_s=0$) : elle fournit le courant demandé par $R_L$ sans que $v_s$ change. Le gain reste $-R_2/R_1=-10$.
En pratique, un AOP réel limite son courant de sortie (quelques dizaines de mA) : avec 100 Ω et 10 V il faudrait 100 mA, ce qu'un AOP courant ne peut pas fournir. Mais dans le modèle idéal, la charge n'intervient pas.""",
    ["Impédance de sortie", "Inverseur"])
