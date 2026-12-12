from commun import Fichier

F = Fichier("SE_N6_Machines_etat", "n6", "N6 — Machines d'état (Moore et Mealy)", page=38)

FIG_STRUCT = r"""
\begin{tikzpicture}[>={Stealth},font=\small,blk/.style={draw,minimum height=1cm,minimum width=1.8cm,align=center}]
\node[blk] (f) at (0,0) {$f$\\combinatoire};
\node[blk] (r) at (3.2,0) {registre\\d'état};
\node[blk] (g) at (6.4,0) {$g$\\combinatoire};
\draw[->] (-2.2,0.25) node[left]{$E$} -- ($(f.west)+(0,0.25)$);
\draw[->] (f) -- node[above]{$ES$} (r); \draw[->] (r) -- node[above]{$EP$} (g);
\draw[->] (g) -- ++(1.5,0) node[right]{$S$};
\draw[->] ($(r.east)+(0.4,0)$) -- ++(0,-1.0) -| ($(f.south)$);
\draw[->,densely dashed] (-1.6,0.25) |- ++(0,1.0) -| node[pos=0.25,above]{Mealy uniquement} (g.north);
\draw[<-] (r.south) -- ++(0,-0.6) node[below]{$H$};
\end{tikzpicture}
"""
FIG_MOORE = r"""
\begin{tikzpicture}[>={Stealth},font=\footnotesize,node distance=2.2cm,every state/.style={minimum size=11mm,inner sep=1pt,align=center}]
\node[state,initial,initial text=] (W) {W\\$Q=0$};
\node[state] (X1) [right=of W] {X1\\$Q=0$};
\node[state] (Y) [below=1.6cm of X1] {Y\\$Q=1$};
\node[state] (X2) [right=of X1] {X2\\$Q=0$};
\path[->] (W) edge[loop above] node{$X=0$} ()
 (W) edge[bend left=15] node[above]{$X=1$} (X1)
 (X1) edge node[above]{$X=1$} (X2)
 (X1) edge node[left]{$X=0$} (Y)
 (X2) edge[loop above] node{$X=1$} ()
 (X2) edge[bend right=40] node[above]{$X=0$} (W)
 (Y) edge[bend left=20] node[below left]{$X=0$} (W)
 (Y) edge[bend right=40] node[right]{$X=1$} (X1);
\end{tikzpicture}
"""
FIG_MEALY = r"""
\begin{tikzpicture}[>={Stealth},font=\footnotesize,every state/.style={minimum size=11mm,inner sep=1pt,align=center}]
\node[state,initial,initial text=] (mW) {W};
\node[state] (mX1) [right=1.9cm of mW] {X1};
\node[state] (mX2) [below=1.4cm of mX1] {X2};
\path[->] (mW) edge[loop above] node{$0/0$} ()
 (mW) edge[bend left=15] node[above]{$1/0$} (mX1)
 (mX1) edge[bend left=15] node[below]{$0/\mathbf 1$} (mW)
 (mX1) edge node[right]{$1/0$} (mX2)
 (mX2) edge[loop right] node{$1/0$} ()
 (mX2) edge node[below left]{$0/0$} (mW);
\node at (1.2,-3.3) {étiquette $X/Q$};
\end{tikzpicture}
"""
FIG_PORTAIL = r"""
\begin{tikzpicture}[>={Stealth},font=\footnotesize,node distance=3.6cm,every state/.style={minimum size=14mm,inner sep=1pt,align=center}]
\node[state,initial,initial text=reset] (E0) {E0 fermé\\(arrêt)\\$M=0$};
\node[state] (E1) [right=of E0] {E1\\ouverture\\$M=1,S=0$};
\node[state] (E2) [right=of E1] {E2 ouvert\\(arrêt)\\$M=0$};
\node[state] (E3) [below=1.4cm of E1] {E3\\fermeture\\$M=1,S=1$};
\path[->] (E0) edge node[above]{$C$} (E1)
 (E1) edge node[above]{$C+O$} (E2)
 (E2) edge[bend left=20] node[below right]{$C$} (E3)
 (E3) edge[bend left=20] node[below left]{$C+P+F$} (E0);
\end{tikzpicture}
"""
FIG_CRIS = r"""
\begin{tikzpicture}[>={Stealth},font=\footnotesize,node distance=4.3cm,every state/.style={minimum size=14mm,inner sep=1pt,align=center}]
\node[state,initial,initial text=reset] (A) {ATTENTE\\CRI$=0$};
\node[state] (B) [right=of A] {COMPTAGE\\CRI$=0$};
\node[state] (C) [right=of B] {CRI\_\\DETECTE\\CRI$=1$};
\path[->] (A) edge[bend left=15] node[above]{ACTIF$=1$ / cpt$:=0$} (B)
 (B) edge[bend left=15] node[below]{ACTIF$=0$} (A)
 (B) edge node[above]{cpt$>99$} (C)
 (C) edge[bend left=35] node[below]{ACTIF$=0$} (A)
 (A) edge[loop above] node{ACTIF$=0$} ()
 (B) edge[loop above] node{sinon : cpt$+1$} ()
 (C) edge[loop above] node{ACTIF$=1$} ();
\end{tikzpicture}
"""

c = F.chapitre("cours", "Questions de cours")

c.q("c1", r"""Structure d'une machine d'état synchrone (schéma). Qu'est-ce qui distingue une machine de **Moore** d'une machine de **Mealy** ?""",
    [r"Moore : $S=g(EP)$, sorties écrites dans les états ; Mealy : $S=g(EP,E)$, sorties sur les transitions", r"Moore n'a pas de registre d'état",
     r"Mealy n'a pas d'horloge", r"Moore : $S=g(EP,E)$ ; Mealy : $S=g(EP)$"],
    0, r"""Dans les deux cas : $ES=f(EP,E)$ (logique combinatoire), puis $EP\leftarrow ES$ au front d'horloge. La différence est la sortie : en **Moore** elle ne dépend que de l'état (stable tout le cycle, mais en retard d'un cycle sur l'entrée) ; en **Mealy** elle dépend aussi de l'entrée (flèche pointillée), d'où une réaction immédiate et souvent moins d'états, mais une sensibilité aux aléas des entrées.""",
    ["Moore et Mealy"], figure=FIG_STRUCT)

c.q("c2", r"""Combien de bascules faut-il au minimum pour coder une machine à $n$ états (codage binaire) ?""",
    [r"$\lceil\log_2 n\rceil$", r"$n$", r"$2^n$", r"$n-1$"],
    0, r"""$k$ bascules donnent $2^k$ codes : il faut $2^k\ge n$. Le codage **one-hot** (une bascule par état, $n$ bascules) est aussi courant sur FPGA (bascules abondantes, logique de décodage plus simple). Les codes inutilisés doivent ramener la machine à un état sûr (`when others`).""",
    ["Codage des états"])

c.q("c3", r"""Qu'est-ce que l'**état** d'une machine séquentielle ?""",
    [r"L'information minimale sur le passé qui, avec les entrées présentes, détermine toute l'évolution future", r"La valeur des sorties à l'instant présent",
     r"La liste complète des entrées reçues depuis le reset", r"Le nombre de fronts d'horloge depuis le démarrage"],
    0, r"""On ne garde du passé que ce qui sert : un détecteur du motif 010 n'a pas besoin de toute l'histoire, seulement de savoir où il en est du motif (rien, « 0 », « 01 »...). Identifier les états, c'est se demander « que faut-il retenir ? ».""",
    ["États"])

c.q("c4", r"""Dans une machine de **Moore**, quand la sortie réagit-elle à une entrée qui vient de changer ?""",
    [r"Après le front d'horloge suivant, une fois l'état mis à jour : un cycle de retard", r"Immédiatement, dans le même cycle",
     r"Jamais : les sorties sont constantes", r"Au front descendant"],
    0, r"""En Moore, la sortie est fonction de l'état seulement : l'entrée modifie l'état suivant, qui n'est chargé qu'au front. La sortie suit donc avec un cycle de retard, mais elle est stable et sans aléa pendant tout le cycle. Mealy supprime ce retard.""",
    ["Moore et Mealy"])

c.q("c5", r"""Comment organise-t-on une grosse machine numérique (par exemple un processeur simple) ?""",
    [r"Une partie opérative (registres, compteurs, additionneurs) pilotée par une partie commande (machine d'état)", r"Une seule machine d'état avec un état par valeur possible des données",
     r"Uniquement de la logique combinatoire", r"Des bascules JK sans horloge"],
    0, r"""Coder toutes les données dans l'état ferait exploser le nombre d'états. On sépare le **chemin de données** (partie opérative) de la **partie commande**, une machine d'état qui décide à chaque cycle quels registres charger, quelle opération faire, en fonction d'indicateurs (zéro, débordement, fin de comptage).""",
    ["Partie opérative et commande"])

c.q("c6", r"""Une lampe change d'état à chaque appui sur un bouton-poussoir, avec une machine à deux états (allumée, éteinte) et une horloge à 1 MHz. Pourquoi faut-il utiliser le **front** de l'appui et non le niveau du bouton ?""",
    [r"Un appui dure des milliers de cycles : avec le niveau, la machine changerait d'état à chaque cycle", r"Parce que le bouton ne fournit pas de niveau",
     r"Pour économiser une bascule", r"Ce n'est pas nécessaire"],
    0, r"""Un appui humain dure environ 100 ms, soit 100 000 cycles à 1 MHz : la lampe basculerait 100 000 fois, avec un état final aléatoire. Il faut d'abord synchroniser le bouton, puis détecter son front ($C=T_r\bar U$, actif un seul cycle par appui).""",
    ["Détection de front"])

e = F.chapitre("exos", "Exercices", page=39)

e.num("e1", r"""Combien de bascules faut-il au minimum pour une machine à 7 états, en codage binaire ?""",
      3, r"""$2^2=4<7\le8=2^3$ : 3 bascules, avec un code inutilisé à renvoyer vers l'état initial (`when others`).""",
      tol=0, notions=["Codage des états"])

e.num("e2", r"""Même machine à 7 états en codage **one-hot**. Combien de bascules ?""",
      7, r"""One-hot : une bascule par état, une seule à 1 à la fois. 7 bascules au lieu de 3, mais les équations de transition et de sortie sont plus simples (on teste une seule bascule).""",
      tol=0, notions=["Codage des états"])

e.q("e3", r"""Machine de Moore ci-dessous (état initial W, entrée $X$, sortie $Q$). Quelle fonction réalise-t-elle ?""",
    [r"$Q=1$ un cycle après que $X$ a présenté le motif 010", r"$Q=1$ quand $X$ a reçu deux 1 consécutifs",
     r"$Q=1$ quand $X=0$", r"$Q=1$ tous les trois cycles"],
    0, r"""Signification des états : W = « rien d'utile » (ou on vient de recevoir 0 après une suite de 1), X1 = « on a reçu 01 », Y = « on a reçu 010 » ($Q=1$), X2 = « au moins deux 1 de suite ». On ne passe par Y qu'après 0, 1, 0 : c'est un détecteur du motif **010**, c'est-à-dire d'une impulsion à 1 d'exactement un cycle. Les motifs peuvent se chevaucher (Y → X1 sur un 1).""",
    ["Analyse d'une machine", "Moore et Mealy"], figure=FIG_MOORE)

e.q("e4", r"""Même machine, en partant de W. L'entrée vaut successivement $X=0,1,1,0$ (une valeur par cycle). Dans quel état est-on après ces quatre fronts ?""",
    [r"W", r"X1", r"X2", r"Y"],
    0, r"""W --0--> W --1--> X1 --1--> X2 --0--> W. Le motif était 0110 : l'impulsion à 1 a duré deux cycles, ce n'est pas un 010, et on revient en W sans être passé par Y.""",
    ["Analyse d'une machine"], figure=FIG_MOORE)

e.num("e5", r"""Même machine, depuis W, avec l'entrée $X=0,1,0,1,0$. Combien de fois la sortie $Q$ passe-t-elle à 1 ?""",
      2, r"""W --0--> W --1--> X1 --0--> **Y** ($Q=1$) --1--> X1 --0--> **Y** ($Q=1$). Deux détections : les motifs 010 se chevauchent (le 0 final du premier est le début du second), et la flèche Y → X1 sur $X=1$ le permet.""",
      tol=0, notions=["Analyse d'une machine"], figure=FIG_MOORE)

e.q("e6", r"""Version **Mealy** du même détecteur (schéma, étiquettes $X/Q$). Par rapport à la version Moore :""",
    [r"Elle a 3 états et $Q$ arrive un cycle plus tôt", r"Elle a 4 états et $Q$ arrive un cycle plus tard",
     r"Elle a 3 états et $Q$ arrive au même moment", r"Elle a 2 états"],
    0, r"""En X1, on sait qu'on a reçu « 01 » : si $X=0$ arrive, Mealy peut mettre $Q=1$ **sur la transition**, dans le même cycle. L'état Y devient inutile (il se comporte comme W). 3 états, et $Q$ en avance d'un cycle ; en contrepartie, $Q$ dépend directement de $X$ et peut avoir des aléas.""",
    ["Moore et Mealy"], figure=FIG_MEALY)

e.q("e7", r"""Portail automatique (graphe ci-dessous) : $C$ = appui détecté, $O$ et $F$ = fins de course ouvert/fermé, $P$ = obstacle. Le portail est en train de se **fermer** (E3) quand un obstacle est détecté. Que se passe-t-il ensuite ?""",
    [r"Il s'arrête (E0) ; l'appui suivant le rouvre", r"Il continue à se fermer", r"Il se rouvre immédiatement", r"Il passe en E2 et l'appui suivant le ferme"],
    0, r"""Transition E3 → E0 sur $C+P+F$ : appui, obstacle ou fin de course arrêtent la fermeture. E0 est l'état « fermé / arrêté » dont l'appui suivant **ouvre** (E0 → E1). Astuce du corrigé : les deux états d'arrêt suffisent, même pour un arrêt en milieu de course. À l'ouverture, en revanche, l'obstacle est ignoré.""",
    ["Conception d'une machine"], figure=FIG_PORTAIL)

e.q("e8", r"""Même portail (Moore). Dans quels états le moteur tourne-t-il ($M=1$), et dans lequel le sens vaut-il $S=1$ (fermeture) ?""",
    [r"$M=1$ dans E1 et E3 ; $S=1$ dans E3", r"$M=1$ dans E0 et E2 ; $S=1$ dans E2", r"$M=1$ partout sauf E0 ; $S=1$ dans E1", r"$M=1$ dans E1 seulement"],
    0, r"""E1 (ouverture) et E3 (fermeture) sont les états de mouvement ; E0 et E2 sont des arrêts. Machine de Moore : sorties écrites dans les états, donc $M=1$ en E1 et E3, et $S=1$ en E3 uniquement. Les entrées de la machine : $C$ (synchronisé, détecté par front), $P$, $O$, $F$.""",
    ["Conception d'une machine"], figure=FIG_PORTAIL)

e.num("e9", r"""Machine de filtrage des cris (graphe), horloge 10 kHz. En entrant dans COMPTAGE, le compteur est mis à 0 ; il augmente de 1 à chaque cycle tant que ACTIF reste à 1, et on passe en CRI_DETECTE dès que cpt > 99. Durée minimale (en ms) d'un cri pour que CRI passe à 1 ?""",
      10, r"""Il faut que le compteur atteigne 100, soit environ 100 cycles dans COMPTAGE (plus un cycle pour y entrer) : $\approx100\times0{,}1\ \mathrm{ms}=10$ ms. Un bruit bref (claquement) ne déclenche donc pas la détection : la machine **filtre** les événements trop courts.""",
      unite="ms", tol=0.3, notions=["Analyse d'une machine"], figure=FIG_CRIS)

e.num("e10", r"""Un compteur modulo 7 (machine sans entrée, $S=1$ dans le seul état 6) est piloté par une horloge à 7 kHz. Fréquence du signal $S$ (en kHz) ?""",
      1, r"""La machine parcourt ses 7 états en anneau : $S$ vaut 1 un cycle sur 7, c'est une impulsion à $7/7=1$ kHz. Un compteur cyclique est un **diviseur de fréquence**.""",
      unite="kHz", tol=0, notions=["Compteur"])
