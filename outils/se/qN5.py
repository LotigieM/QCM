from commun import Fichier

F = Fichier("SE_N5_Contraintes_temporelles", "n5", "N5 — Contraintes temporelles, métastabilité et resynchronisation", page=35)

FIG_CHEMIN = r"""
\begin{circuitikz}[scale=0.75,transform shape,baseline=(r1.pin 3)]
\draw (0,0) node[flipflop D,ff](r1){}; \draw (6,0) node[flipflop D,ff](r2){};
\draw (r1.pin 6) -- ++(0.5,0) node[right,draw,minimum width=2cm,minimum height=1.2cm,anchor=west](cl){logique $T_{pl}$};
\draw (cl.east) -- (r2.pin 1);
\draw (r1.pin 3) -- ++(-0.4,0) node[left]{$clk_1$}; \draw (r2.pin 3) -- ++(-0.4,0) node[left]{$clk_2$};
\node[above] at (r1.north) {R1 : $T_{pd}$}; \node[above] at (r2.north) {R2 : $T_{\text{setup}}$};
\end{circuitikz}
"""
FIG_TC = r"""
\begin{tikzpicture}[font=\footnotesize,xscale=0.9,yscale=0.7]
\draw[thick] (0,2) -- (1,2) -- (1,3) -- (4,3) -- (4,2) -- (7,2) -- (7,3) -- (8,3); \node[left] at (0,2.5) {$clk$};
\draw[thick] (0,0.5) -- (1.8,0.5) -- (2.0,0) -- (2.0,1) -- (2.2,0.5); \node[left] at (0,0.5) {$Q_1$};
\draw[thick] (2.2,0.5) -- (8,0.5);
\draw[thick] (0,-1) -- (5.2,-1) -- (5.4,-1.5) -- (5.4,-0.5) -- (5.6,-1) -- (8,-1); \node[left] at (0,-1) {$D_2$};
\draw[<->] (1,1.3) -- node[above]{$T_{pd}$} (2.0,1.3);
\draw[<->] (2.0,-0.2) -- node[above]{$T_{pl}$} (5.4,-0.2);
\draw[<->] (5.4,-1.9) -- node[below]{$T_{\text{setup}}$} (7,-1.9);
\draw[densely dashed] (1,3) -- (1,-2.2) (7,3) -- (7,-2.2);
\end{tikzpicture}
"""
FIG_SYNC = r"""
\begin{circuitikz}[scale=0.75,transform shape]
\draw (0,0) node[flipflop D,ff](s1){}; \draw (5.4,0) node[flipflop D,ff](s2){};
\draw (s1.pin 1) -- ++(-0.5,0) node[left]{ACTIF (asynchrone)};
\draw (s1.pin 6) -- node[above,font=\scriptsize]{peut être métastable} (s2.pin 1);
\draw (s2.pin 6) -- ++(0.6,0) node[right]{ACTIF synchronisé};
\foreach \b in {s1,s2}{\draw (\b.pin 3) -- ++(-0.3,0) -- ++(0,-0.9) coordinate(\b c);}
\draw (s1c) -- (s2c); \draw (s1c) -- ++(-0.6,0) node[left]{$clk$};
\end{circuitikz}
"""
FIG_FRONT = r"""
\begin{circuitikz}[scale=0.75,transform shape,baseline=(e1.pin 3)]
\draw (0,0) node[flipflop D,ff](e1){}; \draw (4.4,0) node[flipflop D,ff](e2){};
\draw (e1.pin 1) -- ++(-0.5,0) node[left]{$T$};
\draw (e1.pin 6) -- (e2.pin 1); \coordinate (tr) at ($(e1.pin 6)!0.4!(e2.pin 1)$); \node[above left] at (tr) {$T_r$};
\draw (e2.pin 6) -- ++(0.5,0) coordinate(u) node[above]{$U$};
\draw (u) -- ++(0.1,0) node[not port,scale=0.5,anchor=in](iv){};
\draw ($(iv.out)+(0.5,0)$) node[and port,gp,anchor=in 2](ga){};
\draw (iv.out) -- (ga.in 2);
\draw (tr) node[circ]{} -- ++(0,1.3) -| ($(ga.in 1)+(-0.3,0)$) -- (ga.in 1);
\draw (ga.out) -- ++(0.3,0) node[right]{$C=T_r\bar U$};
\foreach \b in {e1,e2}{\draw (\b.pin 3) -- ++(-0.3,0) -- ++(0,-0.9) coordinate(\b c);}
\draw (e1c) -- (e2c); \draw (e1c) -- ++(-0.6,0) node[left]{$clk$};
\end{circuitikz}
"""
FIG_FRONT_T = r"""
\begin{tikztimingtable}[timing/slope=0,timing/rowdist=3ex,xscale=1.1,font=\footnotesize]
$clk$ & 10{1L1H} \\
$T$ & 6.6L13.4H \\
$T_r$ & 7L13H \\
$U$ & 9L11H \\
$C$ & 7L2H11L \\
\end{tikztimingtable}
"""

c = F.chapitre("cours", "Questions de cours")

c.q("c1", r"""Que signifient le temps de **setup** et le temps de **hold** d'une bascule D ?""",
    [r"L'entrée doit être stable $T_{\text{setup}}$ avant le front et $T_{\text{hold}}$ après le front", r"La sortie change $T_{\text{setup}}$ après le front",
     r"L'entrée doit être stable $T_{\text{hold}}$ avant et $T_{\text{setup}}$ après", r"Ce sont les durées haute et basse de l'horloge"],
    0, r"""La bascule échantillonne son entrée dans une petite fenêtre autour du front : il faut $D$ stable de $T_{\text{setup}}$ **avant** à $T_{\text{hold}}$ **après**. Le temps $T_{pd}$ (CP → Q), lui, est le délai entre le front et le changement de la sortie. Violer la fenêtre peut rendre la bascule **métastable**.""",
    ["Setup et hold"])

c.q("c2", r"""Entre deux bascules R1 → logique → R2 (schéma), quelle condition fixe la période d'horloge minimale ?""",
    [r"$T_c\ge T_{pd}+T_{pl,\max}+T_{\text{setup}}+T_{\text{skew}}$", r"$T_c\ge T_{pd}+T_{\text{hold}}$",
     r"$T_c\ge T_{pl,\min}+T_{\text{hold}}$", r"$T_c\ge T_{\text{setup}}+T_{\text{hold}}$"],
    0, r"""Après le front, la sortie de R1 change au bout de $T_{pd}$, le signal traverse la logique en $T_{pl}$, et doit arriver à R2 $T_{\text{setup}}$ **avant le front suivant**. Avec un décalage d'horloge défavorable on ajoute le skew. $F_{\max}$ est l'inverse du maximum de cette somme sur tous les chemins (le **chemin critique**). Voir le chronogramme de la correction.""",
    ["Fréquence maximale", "Chemin critique"], figure=FIG_CHEMIN, fig_expl=FIG_TC)

c.q("c3", r"""La condition de **hold** $T_{pd}+T_{pl,\min}\ge T_{\text{hold}}+T_{\text{skew}}$ :""",
    [r"ne dépend pas de la fréquence d'horloge et porte sur le chemin le plus court", r"se règle en baissant la fréquence",
     r"porte sur le chemin le plus long", r"n'existe que pour les bascules JK"],
    0, r"""Le hold vérifie que la **nouvelle** donnée, lancée par le même front, n'arrive pas trop vite à R2 et n'écrase pas l'ancienne avant la fin de la fenêtre de hold. Cela se joue au même front : la période n'intervient pas, donc **baisser la fréquence ne corrige pas** une violation de hold. C'est le chemin le plus **court** qui est critique ici, et le skew aggrave le problème.""",
    ["Setup et hold"])

c.q("c4", r"""Qu'est-ce que la **métastabilité** d'une bascule ?""",
    [r"Un état indéterminé ou oscillant de la sortie, pendant un temps long et imprévisible, après une violation de setup ou de hold", r"Le fait que la bascule garde sa valeur entre deux fronts",
     r"Une erreur de la table de vérité", r"Un aléa statique dans la logique combinatoire"],
    0, r"""Si l'entrée change pendant la fenêtre setup/hold, la bascule peut rester « en équilibre » entre 0 et 1, et ne retomber d'un côté qu'au bout d'un temps aléatoire (en général court, mais non borné). Les bascules suivantes peuvent alors lire des valeurs différentes. Cela arrive inévitablement avec une entrée **asynchrone**.""",
    ["Métastabilité"])

c.q("c5", r"""Un signal asynchrone (bouton, capteur, autre horloge) entre dans une machine d'état synchrone. Quelles précautions sont correctes ?""",
    [r"Le faire passer par une bascule d'entrée, pour qu'il ne soit lu qu'une fois par toutes les bascules", r"Utiliser deux bascules en série (double synchronisation) pour laisser la métastabilité se résorber",
     r"Le brancher directement sur l'entrée d'horloge des bascules", r"Une seule bascule supprime à coup sûr la métastabilité"],
    [0, 1], r"""Deux problèmes : (1) **incohérence** : si le signal atteint plusieurs bascules par des chemins de retards différents, elles peuvent lire 0 et 1 au même front et la machine part dans un état non prévu ; une bascule d'entrée unique le règle. (2) **Métastabilité** de cette bascule : une seconde bascule laisse un cycle entier pour qu'elle se résorbe. Coût : 1 à 2 cycles de latence. Une seule bascule ne suffit donc pas, et on ne fait jamais d'une entrée asynchrone une horloge.""",
    ["Métastabilité", "Resynchronisation"], figure=FIG_SYNC, multiple=True)

c.q("c6", r"""Détection de front (schéma) : deux bascules $T_r\leftarrow T$, $U\leftarrow T_r$ et $C=T_r\cdot\bar U$. Combien de temps $C$ vaut-il 1 après un appui long sur le bouton ($T$ reste à 1 pendant des milliers de cycles) ?""",
    [r"Un seul cycle d'horloge", r"Tant que le bouton est appuyé", r"Deux cycles", r"Il ne passe jamais à 1"],
    0, r"""Au front où $T_r$ passe à 1, $U$ vaut encore 0 : $C=1$. Au front suivant, $U$ recopie $T_r=1$ et $C$ retombe à 0 pour toute la durée de l'appui. On obtient **une action par appui**, ce qu'il faut pour une machine « appuyer pour changer d'état ». Voir le chronogramme de la correction.""",
    ["Détection de front", "Resynchronisation"], figure=FIG_FRONT, fig_expl=FIG_FRONT_T)

c.q("c7", r"""Pourquoi ne faut-il jamais utiliser la sortie d'une logique combinatoire comme **horloge** ou **reset** d'une bascule ?""",
    [r"Les aléas (impulsions parasites) de cette logique provoqueraient des fronts ou des remises à zéro intempestifs", r"Parce qu'une porte ne peut pas fournir assez de courant",
     r"Parce que c'est interdit en VHDL", r"Parce que cela réduit la consommation"],
    0, r"""En synchrone, les aléas sont sans effet sur les **données** car on ne les lit qu'au front, après stabilisation. Mais sur une horloge ou un reset asynchrone, une impulsion parasite de quelques ns agit immédiatement : faux front, remise à zéro intempestive. On garde une seule horloge propre, et on utilise des entrées d'autorisation (enable).""",
    ["Aléas", "Synchrone"])

e = F.chapitre("exos", "Exercices", page=36)

e.num("e1", r"""Compteur synchrone dont le plus long chemin va d'une bascule à une autre en traversant deux portes ET (3 ns chacune) puis un XOR (5 ns). $T_{pd}=9$ ns, $T_{\text{setup}}=4$ ns, pas de skew. Fréquence maximale (en MHz) ?""",
      41.67, r"""$T_c=T_{pd}+2T_{ET}+T_{XOR}+T_{\text{setup}}=9+6+5+4=24$ ns, d'où $F_{\max}=\frac{1}{24\ \mathrm{ns}}\approx41{,}7$ MHz (le cours arrondit à 41 MHz).""",
      unite="MHz", tol_rel=0.02, notions=["Fréquence maximale", "Chemin critique"])

e.num("e2", r"""Même circuit avec 2 ns de skew d'horloge défavorable. Fréquence maximale (en MHz) ?""",
      38.46, r"""$T_c=24+2=26$ ns, $F_{\max}=\frac{1}{26\ \mathrm{ns}}\approx38{,}5$ MHz.""",
      unite="MHz", tol_rel=0.02, notions=["Fréquence maximale"])

e.num("e3", r"""Même circuit : le chemin le plus **court** va d'une bascule à une autre par un seul XOR (5 ns). $T_{pd}=9$ ns, $T_{\text{hold}}=2$ ns, skew 2 ns. Marge sur la condition de hold, $T_{pd}+T_{pl,\min}-(T_{\text{hold}}+T_{\text{skew}})$, en ns ?""",
      10, r"""$T_{pd}+T_{pl,\min}=9+5=14$ ns $\ge T_{\text{hold}}+T_{\text{skew}}=4$ ns : condition vérifiée avec 10 ns de marge. Le hold devient critique quand le skew approche le temps de propagation minimal.""",
      unite="ns", tol=0, notions=["Setup et hold"])

e.q("e4", r"""Deux chemins entre bascules ($T_{pd}=2$ ns, $T_{\text{setup}}=1$ ns) : (1) trois portes ET de 1,5 ns chacune ; (2) un inverseur (0,5 ns) puis un XOR (5 ns). Lequel est critique et quelle est la période minimale ?""",
    [r"Le chemin (2) : $T_c=8{,}5$ ns", r"Le chemin (1), car il traverse plus de portes : $T_c=7{,}5$ ns", r"Le chemin (1) : $T_c=8{,}5$ ns", r"Les deux : $T_c=7{,}5$ ns"],
    0, r"""(1) : $2+3\times1{,}5+1=7{,}5$ ns. (2) : $2+0{,}5+5+1=8{,}5$ ns. Le chemin critique est le plus long **en temps**, pas en nombre de portes : un XOR peut valoir plusieurs ET. $T_c=8{,}5$ ns, soit $F_{\max}\approx118$ MHz.""",
    ["Chemin critique"])

e.num("e5", r"""Circuit synchrone à 100 MHz avec $T_{pd}=2$ ns, $T_{\text{setup}}=1{,}5$ ns et un skew de 0,5 ns. Retard maximal admissible pour la logique entre deux bascules (en ns) ?""",
      6, r"""$T_c=10$ ns $\ge T_{pd}+T_{pl}+T_{\text{setup}}+T_{\text{skew}}=2+T_{pl}+1{,}5+0{,}5$, donc $T_{pl}\le6$ ns. Au-delà, il faut découper la logique par des registres (pipeline) ou baisser la fréquence.""",
      unite="ns", tol=0, notions=["Fréquence maximale"])

e.q("e6", r"""Signal asynchrone resynchronisé par deux bascules sur une horloge de 10 kHz. Ordre de grandeur du retard introduit ?""",
    [r"100 à 200 µs", r"100 à 200 ns", r"10 à 20 ms", r"Aucun retard"],
    0, r"""La double synchronisation coûte 1 à 2 périodes d'horloge selon l'instant d'arrivée du signal. À 10 kHz, $T=100\ \mathrm{\mu s}$ : 100 à 200 µs, négligeable pour un humain ou un capteur lent.""",
    ["Resynchronisation"], figure=FIG_SYNC)

e.num("e7", r"""$T_{pd}=1$ ns, retard minimal de logique $T_{pl,\min}=0{,}5$ ns, $T_{\text{hold}}=1$ ns. Skew d'horloge maximal admissible (en ns) ?""",
      0.5, r"""Condition de hold : $T_{pd}+T_{pl,\min}\ge T_{\text{hold}}+T_{\text{skew}}\Rightarrow T_{\text{skew}}\le1+0{,}5-1=0{,}5$ ns. Au-delà, la donnée lancée par R1 arriverait à R2 avant la fin de sa fenêtre de hold. On corrige en ajoutant du retard sur le chemin court (pas en baissant la fréquence).""",
      unite="ns", tol=0, notions=["Setup et hold"])

e.num("e8", r"""Deux chemins entre bascules ($T_{pd}=9$ ns, $T_{\text{setup}}=4$ ns) : l'un passe par un inverseur (1 ns) et un ET (3 ns), l'autre par deux ET (3 ns) et un XOR (5 ns). Période minimale (en ns) ?""",
      24, r"""Chemin 1 : $9+1+3+4=17$ ns. Chemin 2 : $9+3+3+5+4=24$ ns. C'est le plus long en **temps** qui compte : $T_c=24$ ns.""",
      unite="ns", tol=0, notions=["Chemin critique"])
