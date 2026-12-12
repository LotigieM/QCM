from commun import Fichier

F = Fichier("SE_N4_Sequentiel_bascules", "n4", "N4 — Logique séquentielle : bascules, registres, compteurs", page=32)

FIG_BASC = r"""
\begin{circuitikz}[scale=0.75,transform shape]
\draw (0,0) node[flipflop D,ff](b1){}; \draw (3.4,0) node[flipflop T,ff](b2){}; \draw (6.8,0) node[flipflop JK,ff](b3){};
\node at (0,-1.9) {D}; \node at (3.4,-1.9) {T}; \node at (6.8,-1.9) {JK};
\end{circuitikz}
"""
FIG_REG = r"""
\begin{circuitikz}[scale=0.8,transform shape]
\foreach \i in {0,1,2,3}{\draw (3.6*\i,0) node[flipflop D,ff](r\i){};
 \draw (r\i.pin 3) -- ++(-0.3,0) -- ++(0,-0.9) coordinate(c\i);}
\draw (r0.pin 1) -- ++(-0.6,0) node[left]{entrée série};
\foreach \i/\j in {0/1,1/2,2/3}{\draw (r\i.pin 6) -- (r\j.pin 1); \draw ($(r\i.pin 6)!0.5!(r\j.pin 1)$) node[circ]{} -- ++(0,0.9) node[above]{$Q_\i$};}
\draw (r3.pin 6) -- ++(0.6,0) node[right]{$Q_3$};
\draw (c0) -- (c3); \draw (c0) -- ++(-0.8,0) node[left]{$H$};
\end{circuitikz}
"""
FIG_BLOC = r"""
\begin{circuitikz}[scale=0.75,transform shape]
\draw (0,0) node[xor port,gp](x0){}; \draw (x0.out) -- ++(0.4,0) node[flipflop D,ff,anchor=pin 1](f0){};
\draw (x0.in 1) -- ++(-3.6,0) node[left]{$A_0$}; \draw (x0.in 2) -- ++(-3.6,0) node[left]{$E$};
\begin{scope}[yshift=-2.6cm]
\draw (0,0) node[xor port,gp](x1){}; \draw (x1.out) -- ++(0.4,0) node[flipflop D,ff,anchor=pin 1](f1){};
\draw (-1.7,-0.6) node[and port,gp](a1){};
\draw (a1.out) -| ($(x1.in 2)+(-0.3,0)$) -- (x1.in 2);
\draw (x1.in 1) -- ++(-3.6,0) node[left]{$A_1$};
\draw (a1.in 1) -- ++(-1.6,0) node[left]{$A_0$}; \draw (a1.in 2) -- ++(-1.6,0) node[left]{$E$};
\end{scope}
\begin{scope}[yshift=-5.6cm]
\draw (0,0) node[xor port,gp](x2){}; \draw (x2.out) -- ++(0.4,0) node[flipflop D,ff,anchor=pin 1](f2){};
\draw (-1.7,-0.6) node[and port,gp](b2){}; \draw (-3.3,-0.95) node[and port,gp](b1){};
\draw (b2.out) -| ($(x2.in 2)+(-0.3,0)$) -- (x2.in 2);
\draw (b1.out) -- ++(0.2,0) |- (b2.in 2);
\draw (x2.in 1) -- ++(-3.6,0) node[left]{$A_2$};
\draw (b2.in 1) -- ++(-1.9,0) node[left]{$A_1$};
\draw (b1.in 1) -- ++(-0.3,0) node[left]{$A_0$}; \draw (b1.in 2) -- ++(-0.3,0) node[left]{$E$};
\end{scope}
\foreach \f/\q in {f0/A_0,f1/A_1,f2/A_2}{\draw (\f.pin 6) -- ++(0.4,0) node[right]{$\q$};
 \draw (\f.pin 3) -- ++(-0.3,0) node[left]{$H$};}
\node[align=left,right] at (6,-2.6) {Les sorties $A_i$ sont rebouclées\\sur les entrées de même nom\\(liaisons non dessinées).};
\end{circuitikz}
"""
FIG_DIV = r"""
\begin{circuitikz}[scale=0.75,transform shape,baseline=(d1.pin 3)]
\draw (0,0) node[flipflop T,ff](d1){}; \draw (4.2,0) node[flipflop T,ff](d2){};
\draw (d1.pin 1) -- ++(-0.4,0) node[left]{1}; \draw (d2.pin 1) -- ++(-0.4,0) node[left]{1};
\draw (d1.pin 3) -- ++(-0.6,0) node[left]{$H$};
\draw (d1.pin 4) -- (d2.pin 3); \draw (d1.pin 6) -- ++(0.5,0) node[right]{$Q_1$};
\draw (d2.pin 6) -- ++(0.5,0) node[right]{$Q_2$};
\end{circuitikz}
"""
FIG_DIV_T = r"""
\begin{tikztimingtable}[timing/slope=0,timing/rowdist=3ex,xscale=1.4,font=\footnotesize]
$H$ & 8{1L1H} \\
$Q_1=f_H/2$ & 1L2H2L2H2L2H2L2H1L \\
$Q_2=f_H/4$ & 3L4H4L4H1L \\
\end{tikztimingtable}
"""
FIG_CHRONO_D = r"""
\begin{tikzpicture}[xscale=0.7,yscale=0.5,thick,font=\footnotesize]
\node[left] at (0,3.5) {$H$}; \node[left] at (0,0.5) {$D$};
\draw (0,3) -- (1,3) -- (1,4) -- (2,4) -- (2,3) -- (3,3) -- (3,4) -- (4,4) -- (4,3) -- (5,3) -- (5,4) -- (6,4) -- (6,3) -- (7,3) -- (7,4) -- (8,4) -- (8,3) -- (9,3) -- (9,4) -- (10,4) -- (10,3) -- (10.5,3);
\draw (0,0) -- (2,0) -- (2,1) -- (4.4,1) -- (4.4,0) -- (5.6,0) -- (5.6,1) -- (7.6,1) -- (7.6,0) -- (8.2,0) -- (8.2,1) -- (8.7,1) -- (8.7,0) -- (10.5,0);
\foreach \x/\n in {1/1,3/2,5/3,7/4,9/5} {\draw[thin,densely dotted] (\x,-0.4) -- (\x,4.4); \node[above] at (\x,4.4) {\n};}
\end{tikzpicture}
"""

c = F.chapitre("cours", "Questions de cours")

c.q("c1", r"""Qu'est-ce qui distingue un circuit **séquentiel synchrone** d'un circuit combinatoire ?""",
    [r"Ses sorties dépendent aussi de l'état mémorisé, et toutes les bascules changent au même front d'horloge", r"Il ne contient aucune porte logique",
     r"Ses sorties ne dépendent que des entrées présentes", r"Il fonctionne sans horloge"],
    0, r"""Combinatoire : sorties = fonction des entrées présentes. Séquentiel : il y a une **mémoire** (l'état). En synchrone, l'état suivant $=f(\text{état présent},\text{entrées})$ est calculé par de la logique combinatoire entre deux fronts, puis chargé dans les bascules au même front actif.""",
    ["Séquentiel"])

c.q("c2", r"""Quelles équations caractérisent les bascules D, T et JK (au front actif) ?""",
    [r"$D:\ Q^+=D$ ; $T:\ Q^+=T\oplus Q$ ; $JK:\ Q^+=J\bar Q+\bar KQ$", r"$D:\ Q^+=\bar D$ ; $T:\ Q^+=TQ$ ; $JK:\ Q^+=JK$",
     r"$D:\ Q^+=D\oplus Q$ ; $T:\ Q^+=T$ ; $JK:\ Q^+=J+K$", r"$D:\ Q^+=D$ ; $T:\ Q^+=\bar Q$ toujours ; $JK:\ Q^+=J\oplus K$"],
    0, r"""**D** recopie son entrée (mémoire d'un bit). **T** bascule si $T=1$, garde son état si $T=0$ : $Q^+=T\oplus Q$. **JK** : 00 mémoire, 01 mise à 0, 10 mise à 1, 11 basculement, ce que résume $Q^+=J\bar Q+\bar KQ$. Aujourd'hui (FPGA, ASIC), on n'utilise plus que des bascules D.""",
    ["Bascules"], figure=FIG_BASC)

c.q("c3", r"""Comment obtenir une bascule **T** et une bascule **D** à partir d'une bascule JK ?""",
    [r"T : $J=K=T$ ; D : $J=D$ et $K=\bar D$", r"T : $J=T$, $K=\bar T$ ; D : $J=K=D$", r"T : $J=K=1$ seulement ; D : impossible", r"T : $J=\bar K=T$ ; D : $J=K=\bar D$"],
    0, r"""$J=K=T$ : si $T=0$ mémoire (00), si $T=1$ basculement (11) : c'est une T.
$J=D$, $K=\bar D$ : si $D=1$, $JK=10$ (mise à 1) ; si $D=0$, $JK=01$ (mise à 0) : $Q^+=D$.""",
    ["Bascules"])

c.q("c4", r"""À quoi sert un **registre à décalage** ?""",
    [r"À convertir des données série en parallèle (et inversement), par exemple pour une liaison série USB ou radio", r"À additionner deux nombres",
     r"À diviser la fréquence par 10", r"À décoder une adresse"],
    0, r"""Chaîne de bascules D où $Q_i$ attaque $D_{i+1}$ : à chaque front, le contenu avance d'un rang. On charge un bit par front (série) et on lit tous les bits ensemble (parallèle), ou l'inverse avec un multiplexeur par bascule pour le chargement parallèle. Autre usage : ligne à retard.""",
    ["Registre à décalage"], figure=FIG_REG)

c.q("c5", r"""Compteur binaire synchrone en bascules T avec autorisation $E$. Quelle est l'entrée de la bascule de rang $i$ ?""",
    [r"$T_i=E\cdot Q_0Q_1\cdots Q_{i-1}$", r"$T_i=Q_{i-1}$", r"$T_i=E+Q_0+\cdots+Q_{i-1}$", r"$T_i=1$ pour toutes les bascules"],
    0, r"""En comptant en binaire, le bit $i$ change exactement quand tous les bits de rang inférieur valent 1 (ex. $0111\to1000$). D'où $T_i=E\cdot Q_0\cdots Q_{i-1}$ ; en bascules D : $D_i=Q_i\oplus(E\cdot Q_0\cdots Q_{i-1})$. Le compte terminal $CT=E\cdot Q_0\cdots Q_{n-1}$ sert à cascader les compteurs.""",
    ["Compteur"])

c.q("c6", r"""Pourquoi préfère-t-on un compteur **synchrone** à un compteur asynchrone (la sortie d'une bascule servant d'horloge à la suivante) ?""",
    [r"Dans l'asynchrone, les retards s'accumulent et créent des états transitoires faux", r"L'asynchrone ne peut pas compter au-delà de 4",
     r"Le synchrone n'a pas besoin d'horloge", r"L'asynchrone consomme moins mais compte à l'envers"],
    0, r"""Dans un compteur asynchrone (« à propagation »), la bascule $i$ ne change qu'après la $i-1$ : pendant la transition $0111\to1000$, on voit passer $0110$, $0100$, $0000$... Ces états faux peuvent être décodés par erreur, et le retard total croît avec le nombre de bits. En synchrone, toutes les bascules changent au même front.""",
    ["Compteur", "Synchrone"])

c.q("c7", r"""Dans un chronogramme, une bascule D (front montant) reçoit un signal $D$ qui change **juste après** un front. Quelle valeur la bascule mémorise-t-elle à ce front ?""",
    [r"La valeur de $D$ juste **avant** le front", r"La valeur de $D$ juste après le front", r"La moyenne des deux", r"Elle ne mémorise rien"],
    0, r"""La bascule échantillonne $D$ **au front** (en respectant setup et hold) : un changement qui arrive après le front ne sera pris en compte qu'au front suivant. Sa sortie change juste après le front, jamais entre deux fronts. C'est un piège classique de lecture de chronogramme.""",
    ["Bascules", "Chronogramme"])

e = F.chapitre("exos", "Exercices", page=33)

e.q("e1", r"""Registre à décalage de 4 bascules (schéma, $Q_0$ reçoit l'entrée série). On transmet le nombre $1101_2$ **poids faible en tête**, un bit par front. Que contient $Q_3Q_2Q_1Q_0$ après 4 fronts ?""",
    [r"$1011$", r"$1101$", r"$0110$", r"$1111$"],
    0, r"""Bits envoyés dans l'ordre : $b_0=1$, $b_1=0$, $b_2=1$, $b_3=1$. Le premier bit reçu a avancé le plus loin : $Q_3=b_0=1$, $Q_2=b_1=0$, $Q_1=b_2=1$, $Q_0=b_3=1$.
Donc $Q_3Q_2Q_1Q_0=1011$, et on relit $1101$ en lisant $Q_0Q_1Q_2Q_3$ : les 4 bits sont disponibles en parallèle.""",
    ["Registre à décalage"], figure=FIG_REG)

e.num("e2", r"""On veut produire 1 Hz à partir d'une horloge de 50 MHz avec un compteur binaire. Combien de bits faut-il au minimum ?""",
      26, r"""Il faut diviser par $5\cdot10^7$. $2^{25}\approx3{,}4\cdot10^7<5\cdot10^7<2^{26}\approx6{,}7\cdot10^7$ : **26 bits**, et le compteur est remis à 0 en atteignant $5\cdot10^7-1$ (compteur modulo $5\cdot10^7$, pas une puissance de 2).""",
      tol=0, notions=["Compteur", "Diviseur de fréquence"])

e.q("e3", r"""Peut-on obtenir une impulsion toutes les 100 ns à partir d'une horloge de 100 MHz avec une chaîne de bascules T (chaque bascule divisant par 2) ?""",
    [r"Non : il faut diviser par 10, qui n'est pas une puissance de 2 ; il faut un compteur modulo 10", r"Oui, avec 3 bascules T et 2 inutilisées",
     r"Oui, avec 10 bascules T", r"Non, il faut une horloge à 10 MHz"],
    0, r"""100 ns à 100 MHz correspond à 10 périodes d'horloge. Une chaîne de $k$ bascules T divise par $2^k$ (2, 4, 8, 16...) : impossible d'obtenir 10. On utilise un **compteur modulo 10** (4 bascules, remise à 0 sur l'état 9) qui émet une impulsion d'un cycle à chaque passage à 0.""",
    ["Diviseur de fréquence", "Compteur"], figure=FIG_DIV, fig_expl=FIG_DIV_T)

e.num("e4", r"""Combien de bascules faut-il au minimum pour un compteur **modulo 10** ?""",
      4, r"""$\lceil\log_2 10\rceil=4$ ($2^3=8<10\le16=2^4$) ; 6 des 16 états sont inutilisés.""",
      tol=0, notions=["Compteur"])

e.num("e5", r"""Compteur binaire synchrone 3 bits piloté par une horloge à 8 MHz. Fréquence du signal $Q_2$ (bit de poids fort), en MHz ?""",
      1, r"""La sortie de rang $i$ est à $f_H/2^{i+1}$ : $Q_0$ à 4 MHz, $Q_1$ à 2 MHz, $Q_2$ à **1 MHz**. Le compteur modulo 8 est aussi un diviseur par 8.""",
      unite="MHz", tol=0, notions=["Diviseur de fréquence"])

e.q("e6", r"""Bloc synchrone (schéma) : $D_0=A_0\oplus E$, $D_1=A_1\oplus A_0E$, $D_2=A_2\oplus A_0A_1E$, état initial 000. Quelle fonction réalise-t-il ?""",
    [r"Compteur modulo 8 avec autorisation $E$", r"Registre à décalage", r"Décompteur modulo 8", r"Diviseur par 3"],
    0, r"""$E=0$ : $D_i=A_i$, l'état est figé. $E=1$ : $D_0=\bar A_0$ (le bit 0 bascule à chaque front), $A_1$ bascule quand $A_0=1$, $A_2$ quand $A_0A_1=1$ : c'est exactement $A+1$ modulo 8 ($000\to001\to\cdots\to111\to000$). C'est la forme « bascules D + OU exclusif » du compteur binaire.""",
    ["Compteur"], figure=FIG_BLOC)

e.q("e7", r"""Même bloc, $E=1$ et état présent $A_2A_1A_0=101$. État suivant ?""",
    [r"$110$", r"$100$", r"$111$", r"$010$"],
    0, r"""$D_0=1\oplus1=0$ ; $D_1=0\oplus(1\cdot1)=1$ ; $D_2=1\oplus(1\cdot0\cdot1)=1$. État suivant $110$ : $5+1=6$.""",
    ["Compteur", "Table des états"], figure=FIG_BLOC)

e.q("e8", r"""Bascule JK avec $J=1$, $K=1$ et $Q=0$. Que vaut $Q$ après le front actif ?""",
    [r"$1$", r"$0$", r"Indéterminé", r"$Q$ oscille pendant tout le cycle"],
    0, r"""$JK=11$ : basculement. $Q^+=J\bar Q+\bar KQ=1\cdot1+0\cdot0=1$. Contrairement à la bascule RS (où 11 est interdit), la JK l'utilise pour basculer.""",
    ["Bascules"])

e.q("e9", r"""Bascule D sensible au front montant de $H$ (chronogramme), $Q=0$ au départ. Que vaut $Q$ après le **5ᵉ** front montant ?""",
    [r"$0$", r"$1$", r"Indéterminé", r"Elle recopie $D$ en permanence"],
    0, r"""On lit $D$ juste avant chaque front montant (numérotés sur le chronogramme) : front 1 : $D=0$ ; front 2 : $D=1$ ; front 3 : $D=0$ ; front 4 : $D=1$ ; front 5 : $D=0$. La sortie prend donc successivement les valeurs $0,1,0,1,0$ : après le 5ᵉ front, $Q=0$.
La courte impulsion de $D$ entre les fronts 4 et 5 n'est vue par **aucun** front : la bascule l'ignore complètement. Une bascule ne voit son entrée qu'aux fronts actifs.""",
    ["Chronogramme", "Bascules"], figure=FIG_CHRONO_D, melanger=False)

e.num("e10", r"""Fréquencemètre : on compte les fronts montants d'un signal pendant une fenêtre $T=0{,}5$ s. Résolution de la mesure (en Hz) ?""",
      2, r"""On compte un nombre **entier** d'impulsions $N$, à une unité près : $f=N/T$ avec une incertitude de $\pm1/T=\pm2$ Hz. Avec $T=1$ s, on aurait $\pm1$ Hz mais un affichage moins réactif : compromis précision / rafraîchissement.""",
      unite="Hz", tol=0, notions=["Compteur", "Fréquencemètre"])
