from commun import Fichier

F = Fichier("SE_A5_Diode_redressement", "a5", "A5 — La diode et le redressement", page=15)

FIG_SIMPLE = r"""
\begin{circuitikz}
\draw (0,0) node[left]{$V_{\mathrm{in}}$} to[D,l=$D$,o-*] (2.2,0) node[above right]{$V_u$} to[R,l=$R_u$] (2.2,-1.8) node[ground]{};
\end{circuitikz}
"""
FIG_MODELES = r"""
\begin{tikzpicture}[>={Stealth},font=\footnotesize,scale=0.85]
\foreach \x/\t in {0/{Modèle 1 : idéale},4.6/{Modèle 2 : seuil},9.2/{Modèle 3 : seuil $+R_d$}}{
 \draw[->] (\x-0.3,0) -- (\x+3,0) node[right]{$V_D$};
 \draw[->] (\x+0.6,-0.3) -- (\x+0.6,2.2) node[above]{$I_D$};
 \node at (\x+1.4,-0.7) {\t};}
\draw[very thick] (-0.2,0) -- (0.6,0) -- (0.6,2);
\draw[very thick] (4.4,0) -- (6.4,0) -- (6.4,2); \node[below] at (6.4,0) {$V_s$};
\draw[very thick] (9,0) -- (11,0) -- (11.8,2); \node[below] at (11,0) {$V_s$}; \node[right] at (11.5,1.3) {pente $1/R_d$};
\end{tikzpicture}
"""
FIG_PRECIS = r"""
\begin{circuitikz}
\draw (0,0) node[op amp](A){};
\draw (A.-) -- ++(-0.6,0) coordinate(n) to[R,l_=$R_0$,-o] ++(-1.6,0) node[left]{$V_{\mathrm{in}}$};
\draw (A.+) -- ++(-0.3,0) -- ++(0,-0.5) node[ground]{};
\draw (A.out) -- ++(0.4,0) coordinate(o) to[D,l=$D_1$] ++(1.6,0) coordinate(s);
\draw (n) to[short,*-] ++(0,1.0) coordinate(t) -- (t -| o) to[D,l_=$D_2$] (o) ;
\draw (o) to[short,*-] (o);
\draw (t) -- ++(0,0.9) coordinate(t2) to[R,l=$R_f$] (t2 -| s) -- (s);
\draw (s) to[short,*-o] ++(0.6,0) node[right]{$V_{\mathrm{out}}$};
\end{circuitikz}
"""
FIG_ECRET = r"""
\begin{circuitikz}
\draw (0,0) node[left]{$V_{\mathrm{in}}$} to[R,l=$R$,o-*] (2.4,0) coordinate(n) to[short,-o] (3.6,0) node[right]{$V_{\mathrm{out}}$};
\draw (n) to[D,l=$D$] (2.4,-2) node[ground]{};
\end{circuitikz}
"""
FIG_DC = r"""
\begin{circuitikz}
\draw (0,0) to[battery1,l=$E$,invert] (0,2) to[D,l=$D$] (2.4,2) to[R,l_=$R$] (2.4,0) -- (0,0);
\draw[->,>={Stealth}] (2.75,1.6) -- node[right]{$I$} (2.75,0.9);
\end{circuitikz}
"""

c = F.chapitre("cours", "Questions de cours")

c.q("c1", r"""Une diode au silicium, avec le modèle « à seuil » ($V_s\approx0{,}6$ V), est passante quand :""",
    [r"la tension anode − cathode atteint $V_s$ et le courant circule de l'anode vers la cathode", r"la tension cathode − anode dépasse $0{,}6$ V",
     r"le courant circule de la cathode vers l'anode", r"elle est toujours passante en régime sinusoïdal"],
    0, r"""Le courant ne traverse la diode que dans le sens de la flèche du symbole, de l'anode (P) vers la cathode (N), et seulement quand $V_{AK}$ atteint le seuil ($\approx0{,}6$ V, potentiel de construction de la jonction). Bloquée, elle ne laisse passer qu'un courant de fuite de quelques fA.""",
    ["Diode", "Modèles"], figure=FIG_MODELES)

c.q("c2", r"""Loi de Shockley $I=I_s\big(e^{V/U_T}-1\big)$ : que vaut $U_T$ à température ambiante ($\approx27\,°\mathrm{C}$) et quel est l'ordre de grandeur de $I_s$ ?""",
    [r"$U_T=kT/q\approx26$ mV ; $I_s\sim$ fA", r"$U_T\approx0{,}6$ V ; $I_s\sim$ mA", r"$U_T\approx26$ mV ; $I_s\sim$ mA", r"$U_T=kT/q\approx2{,}6$ V ; $I_s\sim$ µA"],
    0, r"""$U_T=\frac{kT}{q}=\frac{1{,}38\cdot10^{-23}\times300}{1{,}6\cdot10^{-19}}\approx26$ mV. $I_s$ est minuscule (femtoampères) : il faut $V\approx0{,}6$ V pour que $e^{V/U_T}$ ($\approx e^{23}\approx10^{10}$) donne un courant de l'ordre du mA. C'est pourquoi on modélise souvent la diode par un simple seuil.""",
    ["Shockley"])

c.q("c3", r"""Comment étudie-t-on rigoureusement un circuit contenant des diodes ?""",
    [r"On fait une hypothèse sur l'état de chaque diode, on calcule, puis on vérifie ($I_D\ge0$ si passante, $V_D<V_s$ si bloquée)",
     r"On suppose toutes les diodes passantes, c'est toujours vrai en continu", r"On remplace chaque diode par une résistance de 0,6 Ω",
     r"On applique directement la loi de Shockley à chaque diode en régime sinusoïdal"],
    0, r"""Le circuit est **linéaire par morceaux** : chaque hypothèse (passante / bloquée) donne un circuit linéaire. La vérification fixe le domaine de validité de l'hypothèse. Pour trouver la valeur d'entrée où une diode change d'état, on écrit la **limite de blocage** : $I_D=0$ et $V_D=V_s$ simultanément.""",
    ["Méthode", "Diode"])

c.q("c4", r"""Valeur moyenne d'une sinusoïde d'amplitude $A$ redressée (diodes idéales) en **simple** puis en **double** alternance ?""",
    [r"$A/\pi$ et $2A/\pi$", r"$A/2$ et $A$", r"$2A/\pi$ et $4A/\pi$", r"$A/\sqrt2$ et $A$"],
    0, r"""Sur une demi-période, $\frac{1}{T/2}\int_0^{T/2}A\sin\omega t\,\mathrm{d}t=\frac{2A}{\pi}$. Double alternance : toutes les arches sont positives, moyenne $\frac{2A}{\pi}\approx0{,}64A$. Simple alternance : une arche sur deux, moyenne $\frac{A}{\pi}\approx0{,}32A$. ($A/\sqrt2$ est la valeur **efficace** du sinus.)""",
    ["Redressement"])

c.q("c5", r"""Quelles sont les caractéristiques du **redresseur de précision** à AOP (schéma) par rapport au redresseur simple diode + résistance ?""",
    [r"Il n'a pas de zone morte de 0,6 V : le seuil de la diode est compensé par l'AOP", r"Son gain se règle par $R_f/R_0$",
     r"Il est limité en fréquence (l'AOP doit faire un saut de tension à chaque changement de signe)", r"Il redresse sans inverser le signal",
     r"Il ne nécessite aucune alimentation"],
    [0, 1, 2], r"""La diode $D_1$ est **dans la boucle de contre-réaction** : l'AOP ajuste sa sortie pour compenser le seuil, donc même 10 mV sont redressés. $V_{\mathrm{out}}=-\frac{R_f}{R_0}V_{\mathrm{in}}$ pour $V_{\mathrm{in}}<0$ et $0$ sinon : il redresse **et inverse** (il garde les alternances négatives, remises à l'endroit).
Inconvénients : complexité, alimentation de l'AOP, et limite en fréquence liée au *slew rate* (la sortie de l'AOP doit parcourir environ $\pm V_s$ à chaque changement de signe).""",
    ["Redresseur de précision"], figure=FIG_PRECIS, multiple=True)

c.q("c6", r"""Un signal sinusoïdal pur de fréquence $f$ est redressé. Que contient le spectre du signal redressé ?""",
    [r"Une composante continue et des harmoniques (multiples de $f$ ou $2f$)", r"Uniquement la fréquence $f$", r"Uniquement une composante continue", r"La fréquence $f/2$"],
    0, r"""Le redressement est une opération **non linéaire** : il crée des fréquences absentes de l'entrée. Le signal redressé contient une valeur moyenne (ce qu'on cherche à récupérer avec un filtre passe-bas) et des harmoniques ($2f,4f,\dots$ en double alternance). C'est un piège du cours : ses composantes ne sont plus seulement celles de l'entrée.""",
    ["Redressement"])

e = F.chapitre("exos", "Exercices", page=16)

e.num("e1", r"""Redresseur simple (schéma), modèle 2 (seuil $V_s=0{,}6$ V). Entrée sinusoïdale d'amplitude 3 V. Tension crête de $V_u$ (en V) ?""",
      2.4, r"""Maille : $V_{\mathrm{in}}=V_D+V_u$. Diode bloquée si $V_{\mathrm{in}}<V_s$ ($V_u=0$) ; passante sinon, $V_u=V_{\mathrm{in}}-V_s$. Crête : $3-0{,}6=2{,}4$ V.
Les arches sont aussi plus étroites : la diode ne conduit que pendant que $V_{\mathrm{in}}>0{,}6$ V.""",
      unite="V", tol=0.02, notions=["Redressement", "Modèles"], figure=FIG_SIMPLE)

e.num("e2", r"""Même redresseur, modèle 3 : seuil $V_s=0{,}6$ V et résistance $R_d=5\ \Omega$, avec $R_u=10\ \Omega$. Entrée sinusoïdale d'amplitude 3 V. Tension crête de $V_u$ (en V) ?""",
      1.6, r"""Passante : $V_{\mathrm{in}}=V_s+(R_d+R_u)I_D$ et $V_u=R_uI_D=(V_{\mathrm{in}}-V_s)\dfrac{R_u}{R_u+R_d}$.
Crête : $(3-0{,}6)\times\frac{10}{15}=2{,}4\times\frac23=1{,}6$ V. Avec une charge aussi faible (10 Ω), la résistance de la diode n'est plus négligeable.""",
      unite="V", tol=0.02, notions=["Redressement", "Modèles"], figure=FIG_SIMPLE)

e.num("e3", r"""Diode polarisée à $I_0=10\ \mathrm{mA}$ ($U_T=26$ mV). Résistance dynamique $r_d$ (en Ω) ?""",
      2.6, r"""$r_d=\dfrac{\mathrm{d}V}{\mathrm{d}I}\Big|_{I_0}=\dfrac{U_T}{I_0}=\dfrac{26\ \mathrm{mV}}{10\ \mathrm{mA}}=2{,}6\ \Omega$ (dérivée de $V=U_T\ln(I/I_s)$).
Elle diminue quand le courant de polarisation augmente. En petits signaux, seule $r_d$ intervient (la source de seuil est « éteinte »).""",
      unite="Ω", tol_rel=0.02, notions=["Petit signal", "Shockley"])

e.num("e4", r"""Une sinusoïde de 10 V d'amplitude est redressée en double alternance par des diodes idéales. Valeur moyenne (en V) ?""",
      6.366, r"""$\langle v\rangle=\dfrac{2A}{\pi}=\dfrac{20}{\pi}\approx6{,}37$ V. (En simple alternance : $\frac{A}{\pi}\approx3{,}18$ V.)""",
      unite="V", tol_rel=0.01, notions=["Redressement"])

e.num("e5", r"""Circuit continu (schéma) : $E=5\ \mathrm{V}$, $R=1\ \mathrm{k\Omega}$, diode modèle 2 ($V_s=0{,}6$ V). Courant $I$ (en mA) ?""",
      4.4, r"""Hypothèse : diode passante, $V_D=0{,}6$ V. Maille : $I=\dfrac{E-V_s}{R}=\dfrac{4{,}4}{1000}=4{,}4$ mA.
Vérification : $I>0$, l'hypothèse est cohérente.""",
      unite="mA", tol_rel=0.01, notions=["Méthode", "Modèles"], figure=FIG_DC)

e.q("e6", r"""Même circuit avec $E=0{,}4\ \mathrm{V}$ (modèle 2, $V_s=0{,}6$ V). Que valent $I$ et la tension aux bornes de la diode ?""",
    [r"$I=0$ et $V_D=0{,}4$ V (diode bloquée)", r"$I=-0{,}2$ mA et $V_D=0{,}6$ V", r"$I=0{,}4$ mA et $V_D=0$", r"$I=0$ et $V_D=0{,}6$ V"],
    0, r"""Si l'on suppose la diode passante : $I=\frac{0{,}4-0{,}6}{R}<0$, **impossible**. Elle est donc bloquée : $I=0$, aucune chute dans $R$, et toute la tension $E$ se retrouve aux bornes de la diode : $V_D=0{,}4\ \mathrm{V}<V_s$, ce qui confirme le blocage.""",
    ["Méthode"], figure=FIG_DC)

e.q("e7", r"""Écrêteur (schéma) : diode modèle 2 ($V_s=0{,}6$ V), anode sur la sortie, cathode à la masse ; sortie à vide. Que vaut $V_{\mathrm{out}}$ pour $V_{\mathrm{in}}=+5$ V puis $V_{\mathrm{in}}=-5$ V ?""",
    [r"$+0{,}6$ V puis $-5$ V", r"$+5$ V puis $-0{,}6$ V", r"$+0{,}6$ V puis $-0{,}6$ V", r"$+4{,}4$ V puis $-5$ V"],
    0, r"""$V_{\mathrm{in}}=+5$ V : la diode conduit (courant de la sortie vers la masse) et fixe $V_{\mathrm{out}}=V_s=0{,}6$ V ; $R$ absorbe la différence.
$V_{\mathrm{in}}=-5$ V : $V_{AK}<0$, diode bloquée, aucun courant dans $R$ (sortie à vide) : $V_{\mathrm{out}}=V_{\mathrm{in}}=-5$ V.
C'est un **limiteur** des tensions positives (protection d'entrée).""",
    ["Méthode", "Modèles"], figure=FIG_ECRET)

e.num("e8", r"""Redresseur simple (modèle 2, $V_s=0{,}6$ V) attaqué par une sinusoïde d'amplitude $1{,}2$ V. Pendant quel pourcentage de la période la diode conduit-elle ?""",
      33.3, r"""Elle conduit quand $1{,}2\sin\theta>0{,}6$, soit $\sin\theta>\frac12$ : $\theta\in[30°,150°]$, soit $120°$ sur $360°$, **33 %** de la période.
Avec une diode idéale ce serait 50 %. Plus l'amplitude est faible devant le seuil, plus les arches sont étroites (et elles disparaissent sous 0,6 V : c'est la zone morte que supprime le redresseur de précision).""",
      unite="%", tol=0.5, notions=["Redressement", "Modèles"])

e.q("e9", r"""Redresseur de précision (schéma), AOP idéal, $R_f=R_0$. Quels états des diodes et quelle sortie pour $V_{\mathrm{in}}=+0{,}5$ V ?""",
    [r"$D_2$ passante, $D_1$ bloquée, $V_{\mathrm{out}}=0$", r"$D_1$ passante, $D_2$ bloquée, $V_{\mathrm{out}}=-0{,}5$ V",
     r"$D_1$ passante, $D_2$ bloquée, $V_{\mathrm{out}}=+0{,}5$ V", r"Les deux diodes passantes, $V_{\mathrm{out}}=0$"],
    0, r"""$V^-=0$ (masse virtuelle). Le courant $\frac{V_{\mathrm{in}}}{R_0}>0$ arrive au nœud − et doit repartir vers la sortie de l'AOP : seule $D_2$ (de − vers la sortie de l'AOP) le permet. La sortie de l'AOP descend vers $-0{,}6$ V, $D_1$ est bloquée, aucun courant dans $R_f$ : $V_{\mathrm{out}}=V^-=0$.
Pour $V_{\mathrm{in}}<0$, c'est $D_1$ qui conduit et $V_{\mathrm{out}}=-\frac{R_f}{R_0}V_{\mathrm{in}}>0$. Les deux diodes ne conduisent jamais ensemble.""",
    ["Redresseur de précision"], figure=FIG_PRECIS)

e.num("e10", r"""Radar Doppler à ultrasons : émission à $f_0=40\ \mathrm{kHz}$, célérité $c=340\ \mathrm{m/s}$, cible qui s'éloigne à $v=0{,}5\ \mathrm{m/s}$. Décalage de fréquence $\Delta f=\dfrac{2f_0v}{c}$ de l'écho (en Hz) ?""",
      117.6, r"""Le trajet aller-retour vaut $2x(t)$ : le retard $a(t)=\frac{2x}{c}$ croît de $\frac{2v}{c}$ par seconde, ce qui décale la fréquence reçue de $\Delta f=\frac{2f_0v}{c}=\frac{2\times40\,000\times0{,}5}{340}\approx118$ Hz.
Dans la chaîne du TD, ce battement est extrait par un ampli différentiel, puis redressé et filtré : le signal BF obtenu a la fréquence $\Delta f$.""",
      unite="Hz", tol_rel=0.01, notions=["Chaîne d'acquisition"])
