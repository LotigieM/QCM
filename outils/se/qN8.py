from commun import Fichier

F = Fichier("SE_N8_Composants_numeriques", "n8", "N8 — Composants numériques : microcontrôleurs, FPGA, ASIC, processeurs", page=47)

FIG_PWM = r"""
\begin{tikzpicture}[xscale=0.9,yscale=0.7,thick,font=\footnotesize]
\draw[->,thin] (0,0) -- (9.6,0) node[right]{$t$};
\draw[->,thin] (0,0) -- (0,2.6) node[above]{$v$};
\node[left] at (0,2) {$V_{cc}$};
\draw (0,0) -- (0,2) -- (0.75,2) -- (0.75,0) -- (3,0) -- (3,2) -- (3.75,2) -- (3.75,0) -- (6,0) -- (6,2) -- (6.75,2) -- (6.75,0) -- (9,0);
\draw[dashed,thin] (0,0.5) -- (9.3,0.5) node[right]{$\langle v\rangle$};
\draw[<->,thin] (0,-0.4) -- node[below]{$T$} (3,-0.4);
\draw[<->,thin] (3,2.3) -- node[above]{$\alpha T$} (3.75,2.3);
\end{tikzpicture}
"""

c = F.chapitre("cours", "Questions de cours")

c.q("c1", r"""Qu'est-ce qui distingue un **microcontrôleur** d'un microprocesseur ?""",
    [r"Il intègre sur une puce le CPU, les mémoires (Flash, RAM) et des périphériques (timers, PWM, CAN, UART, I2C, SPI)", r"Il n'a pas de CPU",
     r"Il est reprogrammable au niveau des portes logiques", r"Il exécute plusieurs instructions en vrai parallélisme matériel configurable"],
    0, r"""Le microcontrôleur est un système complet sur une puce pour piloter un objet : on programme (en C) la **séquence** d'utilisation de ses unités, son architecture est figée. Être reconfigurable au niveau des portes et offrir un vrai parallélisme, c'est le propre du **FPGA**.""",
    ["Microcontrôleur"])

c.q("c2", r"""Qu'est-ce qu'un **FPGA** ?""",
    [r"Une matrice de blocs logiques (LUT + bascule D) et d'interconnexions configurables, décrite en VHDL", r"Un processeur généraliste à haute fréquence",
     r"Un circuit dessiné pour une seule application, non modifiable", r"Une mémoire Flash"],
    0, r"""Chaque bloc contient une petite table de vérité programmable (LUT) et une bascule ; on configure aussi les liaisons. Avantages : vrai parallélisme, latence faible et **déterministe**, reprogrammable. Le circuit dessiné pour une seule application, c'est l'**ASIC**.""",
    ["FPGA"])

c.q("c3", r"""Quand choisit-on un **ASIC** plutôt qu'un FPGA ?""",
    [r"Pour de très grands volumes : coût fixe (masques) énorme mais coût unitaire et consommation minimaux", r"Pour un prototype qu'on modifiera souvent",
     r"Pour une petite série de 100 pièces", r"Quand on veut pouvoir corriger le circuit après fabrication"],
    0, r"""L'ASIC est le plus performant et le moins cher **à l'unité**, mais son coût de conception et de fabrication des masques est très élevé et il est impossible de le modifier. Il n'est rentable qu'en grands volumes (téléphones, etc.). Pour un prototype ou une petite série, on prend un FPGA (ou un microcontrôleur).""",
    ["ASIC", "FPGA"])

c.q("c4", r"""Pourquoi la fréquence des processeurs plafonne-t-elle à quelques GHz depuis les années 2000 ?""",
    [r"On ne sait plus évacuer la chaleur : la puissance dynamique $P\approx CV^2f$ croît avec $f$", r"La loi de Moore s'est arrêtée en 2000",
     r"Les mémoires ne savent pas stocker plus vite", r"Les transistors ne peuvent pas commuter plus vite que 3 GHz"],
    0, r"""La densité de transistors a continué à augmenter (loi de Moore), mais la puissance dissipée par unité de surface est devenue ingérable. Plutôt que d'augmenter $f$, on multiplie les **cœurs**, dont le gain est limité par la loi d'Amdahl.""",
    ["Processeurs", "Consommation"])

c.q("c5", r"""Loi d'**Amdahl** : un programme a une fraction séquentielle $S$ (non parallélisable). Quel gain maximal avec une infinité de cœurs ?""",
    [r"$1/S$", r"Infini", r"$1/(1-S)$", r"$N_{\text{cœurs}}$"],
    0, r"""$\text{gain}=\dfrac{1}{S+P/N}$ avec $S+P=1$. Quand $N\to\infty$, la partie parallèle devient instantanée et il reste la partie séquentielle : gain $\to1/S$. Avec 10 % de séquentiel, jamais plus que 10, quel que soit le nombre de cœurs.""",
    ["Amdahl"])

c.q("c6", r"""Sur un Arduino, que produit `analogWrite(broche, val)` ?""",
    [r"Un signal carré (PWM) de rapport cyclique $\alpha=\text{val}/255$, dont la valeur moyenne vaut $\alpha V_{cc}$", r"Une tension continue $\text{val}/255\times V_{cc}$",
     r"Une lecture du CAN 10 bits", r"Un signal sinusoïdal"],
    0, r"""Ce n'est **pas** une tension continue : c'est une modulation de largeur d'impulsion. C'est l'inertie de la charge (moteur, œil devant une LED, filtre RC) qui moyenne. Elle n'existe que sur certaines broches (3, 5, 6, 9, 10, 11 sur un UNO). `analogRead`, lui, lit le CAN 10 bits.""",
    ["Arduino", "PWM"], figure=FIG_PWM)

c.q("c7", r"""Processeur (programme) ou logique dédiée (FPGA/ASIC) : quels arguments favorisent la **logique dédiée** ?""",
    [r"Rapidité et vrai parallélisme", r"Temps réel strict (latence déterministe)", r"Comportements complexes faciles à modifier", r"Facilité de programmation"],
    [0, 1], r"""La logique dédiée exécute tout en parallèle à chaque cycle, avec une latence connue au cycle près, et consomme moins pour une tâche donnée. Le processeur est plus **souple** : facile à programmer, adapté aux comportements complexes et changeants. Les SoC combinent les deux.""",
    ["FPGA", "Processeurs"], multiple=True)

e = F.chapitre("exos", "Exercices", page=48)

e.num("e1", r"""Un programme a 10 % de partie séquentielle. Gain d'Amdahl sur 8 cœurs ?""",
      4.71, r"""$\text{gain}=\dfrac{1}{0{,}1+0{,}9/8}=\dfrac{1}{0{,}1+0{,}1125}=\dfrac{1}{0{,}2125}\approx4{,}7$. Loin des 8 espérés : la partie séquentielle domine vite.""",
      tol=0.05, notions=["Amdahl"])

e.num("e2", r"""Un programme a 25 % de partie séquentielle. Gain maximal, même avec une infinité de cœurs ?""",
      4, r"""$\lim_{N\to\infty}\frac{1}{S+P/N}=\frac1S=\frac{1}{0{,}25}=4$.""",
      tol=0, notions=["Amdahl"])

e.num("e3", r"""Arduino alimenté en 5 V : `analogWrite(9, 64)`. Valeur moyenne de la tension de sortie (en V) ?""",
      1.255, r"""$\alpha=\frac{64}{255}\approx0{,}251$ et $\langle v\rangle=\alpha V_{cc}\approx1{,}25$ V. La sortie bascule en réalité entre 0 et 5 V (environ 490 Hz sur la broche 9) ; seule sa moyenne vaut 1,25 V.""",
      unite="V", tol_rel=0.02, notions=["PWM", "Arduino"], figure=FIG_PWM)

e.num("e4", r"""Arduino UNO, CAN 10 bits de référence 5 V : `analogRead(A0)` renvoie 512. Tension mesurée (en V) ?""",
      2.5, r"""10 bits : 1024 niveaux, pas $q=\frac{5}{1024}\approx4{,}9$ mV. $512\times q=2{,}5$ V (exactement la moitié de la pleine échelle).""",
      unite="V", tol=0.01, notions=["Arduino", "Quantification"])

e.q("e5", r"""Dans la boucle `loop()` d'un Arduino, on doit faire clignoter une LED toutes les 500 ms **tout en** surveillant un bouton en permanence. Quelle approche est correcte ?""",
    [r"Comparer `millis()` à l'instant du dernier changement, sans bloquer", r"Utiliser `delay(500)` entre chaque changement de la LED",
     r"Lire le bouton une fois dans `setup()`", r"Utiliser `analogWrite` sur le bouton"],
    0, r"""`delay()` est **bloquant** : pendant 500 ms, le programme ne fait rien d'autre, un appui bref serait manqué. Avec `millis()` (temps écoulé depuis le démarrage), on teste à chaque passage si 500 ms se sont écoulées, et on lit le bouton (`digitalRead`) à **chaque** tour de boucle.""",
    ["Arduino"])

e.q("e6", r"""Sur un Arduino UNO, on écrit `analogWrite(13, 100)`. Que se passe-t-il ?""",
    [r"La broche 13 n'a pas de PWM : la sortie vaut 0 ou 1 selon un seuil (ici 0, car 100 < 128)", r"On obtient une PWM de rapport cyclique 100/255",
     r"On obtient une tension continue de 1,96 V", r"La carte se bloque"],
    0, r"""Sur un UNO, la PWM n'existe que sur les broches 3, 5, 6, 9, 10, 11. Sur une autre broche, `analogWrite` se comporte comme `digitalWrite` avec un seuil à 128. Piège présent dans les sujets 2019 et 2023 (le principe de l'exercice reste valable).""",
    ["Arduino", "PWM"])

e.num("e7", r"""Un circuit CMOS consomme 2 W à 1,2 V. On baisse la tension à 0,9 V à fréquence et capacité égales. Nouvelle puissance dynamique (en W) ?""",
      1.125, r"""$P\propto V^2$ : $P'=2\times\big(\frac{0{,}9}{1{,}2}\big)^2=2\times0{,}5625=1{,}125$ W. Baisser la tension est le levier le plus efficace (mais il ralentit les transistors, donc impose souvent de baisser aussi $f$).""",
      unite="W", tol_rel=0.01, notions=["Consommation"])

e.q("e8", r"""Projet : traiter en temps réel 16 voies d'ultrasons à 500 kéch/s chacune (filtrage et détection simultanés), en petite série. Quel composant choisir pour le traitement ?""",
    [r"Un FPGA", r"Un microcontrôleur 8 bits seul", r"Un ASIC", r"Un microprocesseur de bureau sous système d'exploitation"],
    0, r"""Il faut un **vrai parallélisme** (16 voies à traiter en même temps, $8\cdot10^6$ échantillons/s) avec une latence déterministe : logique dédiée. En petite série, l'ASIC n'est pas rentable (masques) : **FPGA**. Un petit microcontrôleur n'a pas la puissance, un PC n'offre pas de temps réel strict.""",
    ["FPGA"])
