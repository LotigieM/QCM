from commun import Fichier

F = Fichier("HF_H7_Friis_bilan_liaison", "h7", "H7 — Friis et bilan de liaison", page=17)

FIG_FRIIS = r"""
\begin{tikzpicture}[scale=0.9]
\draw[thick,fill=black!8] (0,-0.5) rectangle (1.4,0.5); \node at (0.7,0) {$P_i$};
\draw[thick] (1.4,0) -- (1.9,0); \draw[very thick] (2.3,-0.8) arc[start angle=-60,end angle=60,radius=0.92]; \node[below] at (2.1,-0.8) {$G_t$};
\foreach \r in {1,1.7,2.4,3.1,3.8} { \draw[black!45,thick] ({1.9+\r*cos(20)},{\r*sin(20)}) arc[start angle=20,end angle=-20,radius=\r]; }
\draw[cote] (2.3,-1.4) -- node[below]{$R$} (8.6,-1.4);
\draw[very thick] (9.1,-0.8) arc[start angle=240,end angle=120,radius=0.92]; \node[below right] at (9.2,-0.75) {$G_r$};
\draw[thick] (9.5,0) -- (10,0); \draw[thick,fill=black!8] (10,-0.5) rectangle (11.4,0.5); \node at (10.7,0) {$P_o$};
\end{tikzpicture}
"""

FIG_CHAINE = r"""
\begin{tikzpicture}[node distance=0.35cm, bloc/.style={draw,thick,rounded corners=2pt,fill=black!6,align=center,font=\small,minimum height=0.95cm,inner sep=3pt}]
\node[bloc] (s) {Soleil\\1 kW/m$^2$};
\node[bloc,right=of s] (pv) {PV\\$\eta_{PV}$};
\node[bloc,right=of pv] (hf) {conv. HF\\$\eta_{HF}$};
\node[bloc,right=of hf] (tx) {antenne\\$\eta_a$};
\node[bloc,right=of tx,fill=black!15] (p) {espace\\(Friis)};
\node[bloc,right=of p] (rx) {rectennas\\$\eta_a$};
\node[bloc,right=of rx] (dc) {DC\\$\eta_{DC}$};
\foreach \a/\b in {s/pv,pv/hf,hf/tx,tx/p,p/rx,rx/dc} \draw[->,thick] (\a) -- (\b);
\end{tikzpicture}
"""

c = F.chapitre("cours", "7.0 Questions de cours")

c.q("c1", r"""Quelle est la formule de **Friis** entre une antenne d'émission (gain $G_t$) et une antenne de réception (gain $G_r$) distantes de $R$, adaptées et de polarisations identiques (schéma) ?""",
    [r"$\dfrac{P_o}{P_i}=\dfrac{G_tG_r}{(4\pi R/\lambda)^2}$", r"$\dfrac{P_o}{P_i}=\dfrac{G_tG_r}{4\pi R^2}$",
     r"$\dfrac{P_o}{P_i}=\dfrac{G_tG_r\lambda^2}{(4\pi)^3R^4}$", r"$\dfrac{P_o}{P_i}=G_tG_r\Big(\dfrac{4\pi R}{\lambda}\Big)^2$"],
    0, r"""Deux étapes : (1) densité de puissance au récepteur $U_{inc}=\frac{G_tP_i}{4\pi R^2}$ ; (2) puissance captée par l'aire effective $A_e=\frac{G_r\lambda^2}{4\pi}$. Produit :
$$P_o=\frac{G_tP_i}{4\pi R^2}\cdot\frac{G_r\lambda^2}{4\pi}=P_i\frac{G_tG_r}{(4\pi R/\lambda)^2}.$$
La proposition B oublie l'aire effective (le résultat n'est même pas sans dimension). La C est l'équation du **radar** (aller-retour, en $1/R^4$).""",
    ["Friis"], figure=FIG_FRIIS)

c.q("c2", r"""Quelle est l'aire effective d'une antenne de gain $G$ à la longueur d'onde $\lambda$ ?""",
    [r"$A_e=\dfrac{G\lambda^2}{4\pi}$", r"$A_e=\dfrac{4\pi G}{\lambda^2}$", r"$A_e=G\lambda^2$", r"$A_e=\dfrac{G}{4\pi\lambda^2}$"],
    0, r"""C'est la relation $G=4\pi A_e/\lambda^2$ retournée. Elle vaut pour **toute** antenne (réciprocité), même filaire : un dipôle demi-onde ($G=1{,}64$) à 900 MHz a $A_e=1{,}64\times0{,}333^2/4\pi\approx0{,}0145$ m², bien plus que sa « surface » physique.
Contrôle d'unités : $G$ sans dimension, $\lambda^2$ en m².""",
    ["Aire effective", "Friis"])

c.q("c3", r"""Dans $\dfrac{P_o}{P_i}=\dfrac{G_tG_r}{(4\pi R/\lambda)^2}L_{mis}$, que contient le facteur $L_{mis}=(1-|\Gamma_t|^2)(1-|\Gamma_r|^2)|\hat p_t\cdot\hat p_r^*|^2$ ?""",
    [r"Les pertes par désadaptation des deux antennes et par désalignement des polarisations",
     r"Les pertes ohmiques des antennes",
     r"L'atténuation par la pluie",
     r"La perte d'espace libre"],
    0, r"""$1-|\Gamma|^2$ : fraction de puissance acceptée par chaque antenne (voir les lignes). $|\hat p_t\cdot\hat p_r^*|^2$ : projection de la polarisation reçue sur celle de l'antenne de réception : 1 si alignées, $\cos^2\psi$ pour un angle $\psi$ entre deux polarisations rectilignes, **0** en polarisations croisées, $1/2$ entre une rectiligne et une circulaire.
Les pertes ohmiques sont déjà dans les gains ($G=\eta D$) ; la pluie s'ajoute à part.""",
    ["Friis", "Polarisation"])

c.q("c4", r"""Pourquoi ne peut-on pas obtenir $P_o/P_i\to1$ en augmentant **seulement** le gain $G_t$ de l'émetteur ?""",
    [r"Friis suppose le champ lointain ($R>2W^2/\lambda$) ; en l'écrivant à $R_{FF}$ on obtient la borne $P_o/P_i<\dfrac{G_r}{4G_t}$, qui diminue quand $G_t$ augmente",
     r"On peut : il suffit d'un gain assez grand",
     r"Parce que le gain d'une antenne est limité à 30 dBi",
     r"Parce que la puissance reçue ne dépend pas de $G_t$"],
    0, r"""Un grand gain exige une grande antenne, et donc un champ lointain très éloigné : $R_{FF}=2W^2/\lambda$ avec $G_t\approx4\pi W^2/\lambda^2$. En remplaçant $R$ par $R_{FF}$ dans Friis :
$$\frac{P_o}{P_i}<\frac{G_tG_r}{(4\pi R_{FF}/\lambda)^2}=\frac{G_r}{4G_t}.$$
En champ lointain, on ne récupère donc raisonnablement pas plus du quart de la puissance émise. Avec deux antennes identiques très proches (champ proche), on peut s'approcher de 1, mais Friis ne s'applique plus.""",
    ["Friis", "Champ lointain"])

c.q("c5", r"""Un bilan de liaison impose $P_o$ connu. Quelles affirmations sont vraies ?""",
    [r"Il ne fixe que le produit $G_tG_r$ (ou $A_tA_r$) : on répartit selon les contraintes (taille, poids, coût)",
     r"Gain et puissance d'émission ont le même poids dans le bilan, mais pas le même coût",
     r"Il faut vérifier à la fin que $P_o<P_i$, que le champ lointain est respecté et que les antennes ont une taille réaliste",
     r"Il impose séparément $G_t$ et $G_r$",
     r"Augmenter $G_t$ élargit le faisceau"],
    [0, 1, 2], r"""Friis est symétrique en $G_t$ et $G_r$ : un satellite léger avec petite antenne peut être compensé par une grande station au sol. Doubler $P_i$ ou doubler $G_t$ donne le même $P_o$, mais un gain plus fort implique une antenne plus grande et un faisceau **plus étroit** (pointage plus délicat).
Les vérifications finales évitent les résultats absurdes (rendement $>1$, antenne de 2 km…).""",
    ["Bilan de liaison"], multiple=True)

c.q("c6", r"""Pourquoi un téléphone mobile utilise-t-il une antenne de gain proche de 1 (0 dBi), alors qu'un gain plus élevé améliorerait le bilan ?""",
    [r"Pour recevoir et émettre quelle que soit son orientation, inconnue et changeante",
     r"Parce qu'une antenne directive serait trop lourde",
     r"Parce que le gain n'intervient pas dans le bilan",
     r"Parce que la station de base est toujours au-dessus du téléphone"],
    0, r"""Un gain élevé n'est utile que si le faisceau est pointé vers l'autre antenne. Un téléphone tourne dans tous les sens : un diagramme quasi omnidirectionnel garantit la liaison. C'est la station de base qui porte le gain (15 à 18 dBi), en concentrant le rayonnement en élévation vers sa cellule tout en restant large en azimut sur son secteur.""",
    ["Bilan de liaison"], page=19)

c.q("c7", r"""Quelle est la différence entre le **rendement de transmission** $P_o/P_i$ et le **rendement de rayonnement** $\eta=G/D$ ?""",
    [r"$P_o/P_i$ concerne toute la liaison (dont la propagation), $\eta$ concerne une seule antenne (pertes ohmiques)",
     r"Ce sont deux noms de la même grandeur",
     r"$\eta$ inclut la perte d'espace libre",
     r"$P_o/P_i$ est toujours supérieur à $\eta$"],
    0, r"""$\eta$ est intrinsèque à une antenne : la fraction de la puissance acceptée qui est rayonnée (souvent 0,7 à 0,99). $P_o/P_i$ est le bilan de toute la chaîne : il contient la perte d'espace libre et vaut souvent $10^{-6}$ à $10^{-15}$. Les confondre est un piège classique dans les bilans.""",
    ["Bilan de liaison", "Directivité et gain"], page=19)

c.q("c8", r"""Pourquoi les projets de transmission d'énergie depuis l'espace visent-ils les bandes ISM à 2,45 ou 5,8 GHz ?""",
    [r"Contraintes réglementaires plus faibles et, à 2,45 GHz, faible atténuation par la pluie",
     r"Parce que les antennes y sont les plus petites possibles",
     r"Parce que la perte d'espace libre n'y existe pas",
     r"Parce que l'ionosphère réfléchit ces fréquences vers le sol"],
    0, r"""Les bandes ISM (industrielles, scientifiques et médicales) sont ouvertes aux usages non télécoms de forte puissance (fours à micro-ondes). 2,45 GHz traverse bien l'atmosphère et la pluie ; 5,8 GHz permet des antennes plus petites pour le même gain, avec une atténuation un peu plus forte.
L'ionosphère ne réfléchit que sous quelques dizaines de MHz : le GHz la traverse.""",
    ["Bilan de liaison"], page=19)

e = F.chapitre("exos", "7.1 Exercices")

e.num("e1", r"""Calculer la perte d'espace libre $20\log_{10}(4\pi R/\lambda)$ pour $R=1$ km à 2,4 GHz. Réponse en dB.""",
      100.0, r"""$\lambda=3\cdot10^8/2{,}4\cdot10^9=0{,}125$ m. $4\pi R/\lambda=4\pi\times1000/0{,}125=1{,}005\cdot10^5$, soit $20\log_{10}(1{,}005\cdot10^5)\simeq100$ dB.
Repères : +6 dB quand $R$ double, +6 dB quand $f$ double (à gains fixés).""",
      unite="dB", tol=0.2, notions=["Friis"])

e.num("e2", r"""Un point d'accès émet 20 dBm avec une antenne de 10 dBi ; le récepteur, à 1 km, a aussi 10 dBi. Fréquence 2,4 GHz, tout est adapté et aligné. Quelle puissance reçoit-on, en dBm ?""",
      -60.0, r"""En dB, Friis devient une somme :
$$P_o=P_i+G_t+G_r-20\log_{10}\frac{4\pi R}{\lambda}=20+10+10-100{,}0\simeq-60\ \text{dBm}.$$
Soit 1 nW. C'est la façon la plus rapide de vérifier un bilan.""",
      unite="dBm", tol=0.3, notions=["Friis", "Bilan de liaison"], figure=FIG_FRIIS)

e.num("e3", r"""Deux antennes **isotropes** sont distantes de 500 m à 1,8 GHz. Que vaut $P_o/P_i$, en dB ?""",
      -91.5, r"""$\lambda=1/6$ m, $4\pi R/\lambda=4\pi\times500\times6=3{,}77\cdot10^4$, au carré $1{,}42\cdot10^9$. Donc $P_o/P_i=7{,}0\cdot10^{-10}$, soit $-91{,}5$ dB.
Ordre de grandeur à retenir : des rapports de $10^{-8}$ à $10^{-10}$ sur quelques centaines de mètres, d'où l'intérêt du gain de la station de base et des récepteurs très sensibles.""",
      unite="dB", tol=0.3, notions=["Friis"])

e.num("e4", r"""Faisceau hertzien à 18 GHz entre deux antennes **identiques** distantes de 10 km. L'émetteur fournit 0,5 W ; le récepteur exige $-70$ dBm. Quel gain minimal faut-il pour chaque antenne, en dBi ?""",
      20.3, r"""$\lambda=1/60$ m, $(4\pi R/\lambda)^2=(7{,}54\cdot10^6)^2=5{,}68\cdot10^{13}$. $P_{min}=10^{-10}$ W.
$$G^2\ge\frac{P_{min}}{P_i}\Big(\frac{4\pi R}{\lambda}\Big)^2=\frac{10^{-10}}{0{,}5}\times5{,}68\cdot10^{13}=1{,}14\cdot10^4\ \Rightarrow\ G\ge107\ (20{,}3\ \text{dBi}).$$
Vérification en dB : $27+2\times20{,}3-137{,}6=-70$ dBm.""",
      unite="dBi", tol=0.2, notions=["Bilan de liaison", "Friis"])

e.num("e5", r"""Une parabole d'efficacité $\eta_a=0{,}6$ doit avoir un gain de 107 (20,3 dBi) à 18 GHz. Quel est son diamètre, en cm ?""",
      7.07, r"""$A_e=\dfrac{G\lambda^2}{4\pi}=\dfrac{107\times(1/60)^2}{4\pi}=2{,}36\cdot10^{-3}$ m². Avec $A_e=\eta_a\pi d^2/4$ :
$$d=2\sqrt{\frac{A_e}{\pi\eta_a}}=2\sqrt{\frac{2{,}36\cdot10^{-3}}{0{,}6\pi}}\simeq7{,}1\ \text{cm}.$$
Le champ lointain commence à $2d^2/\lambda=0{,}6$ m $\ll10$ km : Friis s'applique.""",
      unite="cm", tol_rel=0.02, notions=["Aire effective", "Bilan de liaison"])

e.q("e6", r"""Une liaison fonctionne juste à la limite de sensibilité. On veut **doubler la portée**. Quelles modifications suffisent (chacune seule) ?""",
    [r"Multiplier par 4 la puissance émise", r"Doubler le gain de chacune des deux antennes",
     r"À dimensions d'antennes fixées, doubler la fréquence (si l'atmosphère le permet)",
     r"Doubler la puissance émise", r"À dimensions d'antennes fixées, multiplier la fréquence par $\sqrt2$"],
    [0, 1, 2], r"""$P_o\propto P_iG_tG_r/R^2$ à $\lambda$ fixée : doubler $R$ divise $P_o$ par 4, il faut regagner un facteur 4.
- $P_i\times4$ : oui ; $P_i\times2$ ne suffit pas.
- $G_t\times2$ et $G_r\times2$ : $\times4$, oui (diamètres $\times\sqrt2$).
- À **aires fixées**, la forme $\frac{P_o}{P_i}=\frac{A_tA_r}{(\lambda R)^2}$ montre que $P_o\propto f^2/R^2$ : il faut $f\times2$. Avec $f\times\sqrt2$, chaque gain double ($\times4$ au total) mais le facteur $\lambda^2$ de Friis est divisé par 2 : il ne reste qu'un facteur 2.
Monter en fréquence augmente aussi l'atténuation par la pluie et la précision de pointage requise.""",
    ["Bilan de liaison"], multiple=True)

e.num("e7", r"""Une liaison a $|\Gamma_t|=|\Gamma_r|=0{,}3$ et deux antennes à polarisation rectiligne tournées de 45° l'une par rapport à l'autre. Que vaut le facteur de pertes $L_{mis}$, en dB ?""",
      -3.83, r"""$1-|\Gamma|^2=0{,}91$ pour chaque antenne ; $|\hat p_t\cdot\hat p_r|^2=\cos^245°=0{,}5$.
$$L_{mis}=0{,}91\times0{,}91\times0{,}5=0{,}414\ \Rightarrow\ 10\log_{10}0{,}414\simeq-3{,}83\ \text{dB}.$$
La polarisation coûte ici 3 dB, les désadaptations 0,8 dB. À 90°, la liaison serait coupée (polarisations croisées).""",
      unite="dB", tol=0.05, notions=["Friis", "Polarisation"])

e.num("e8", r"""Quelle est l'aire effective d'une antenne de 30 dBi à 10 GHz, en m² ?""",
      0.0716, r"""$G=1000$, $\lambda=0{,}03$ m : $A_e=\dfrac{1000\times9\cdot10^{-4}}{4\pi}\simeq0{,}0716$ m², soit par exemple une parabole d'environ 37 cm de diamètre avec $\eta_a=0{,}65$.""",
      unite="m²", tol_rel=0.02, notions=["Aire effective"])

e.num("e9", r"""Transmission d'énergie solaire (schéma) : on veut 1 MW continu au sol. Rendements : $\eta_{PV}=0{,}3$, $\eta_{HF}=0{,}8$, $\eta_a=0{,}9$ pour chaque antenne, $\eta_{DC}=0{,}75$ ; irradiance 1 kW/m². On suppose qu'au mieux un quart de la puissance rayonnée est captée (borne de Friis). Quelle surface de panneaux faut-il au minimum, en m² ?""",
      27435, r"""On remonte la chaîne. Puissance HF à fournir à l'antenne d'émission :
$$P_T=\frac{P_o}{\eta_a\cdot\frac14\cdot\eta_a\cdot\eta_{DC}}=\frac{10^6}{0{,}9\times0{,}25\times0{,}9\times0{,}75}=6{,}58\ \text{MW}.$$
Puissance solaire captée : $P_T/(\eta_{PV}\eta_{HF})=6{,}58/0{,}24=27{,}4$ MW, soit $S=27{,}4\cdot10^6/1000\simeq27\,400$ m² (un carré de 166 m de côté).
Chaque rendement compte : un projet de 100 MW demande des kilomètres carrés de panneaux.""",
      unite="m²", tol_rel=0.02, notions=["Bilan de liaison"], figure=FIG_CHAINE)

e.num("e10", r"""Une rectenna isolée capte $P_s=10$ mW et débite sur une charge $R_L=50\ \Omega$. Avec $P_s=\dfrac{V_o^2}{8R_L}$ ($V_o$ tension crête à vide du générateur équivalent), que vaut $V_o$, en V ?""",
      2.0, r"""$V_o=\sqrt{8R_LP_s}=\sqrt{8\times50\times0{,}01}=\sqrt4=2$ V.
Le facteur 8 vient de la crête ($\times2$ par rapport à l'efficace au carré) et de l'adaptation (la charge ne voit que la moitié de la tension). Si la diode de redressement exige plus de tension, il faut plus de puissance par rectenna, donc des éléments plus directifs (moins nombreux).""",
      unite="V", tol_rel=0.01, notions=["Bilan de liaison"])

e.q("e11", r"""Deux paraboles identiques de 1 m de diamètre à 10 GHz se font face à 20 m. Peut-on appliquer Friis ?""",
    [r"Non : $R_{FF}=2d^2/\lambda\simeq67$ m $>20$ m, on est en champ proche ; Friis surestimerait la puissance reçue (et pourrait dépasser $P_i$)",
     r"Oui, Friis s'applique à toute distance",
     r"Oui car les deux antennes sont identiques",
     r"Non car Friis n'est valable que pour des antennes isotropes"],
    0, r"""$\lambda=3$ cm : $R_{FF}=2\times1/0{,}03\simeq67$ m. À 20 m, l'onde n'est pas encore localement plane sur l'ouverture de réception. Avec $G\approx6600$ ($\eta_a=0{,}6$), Friis donnerait $P_o/P_i=G^2/(4\pi R/\lambda)^2\approx4{,}4\cdot10^7/7{,}0\cdot10^7\approx0{,}62$, une valeur qui n'a plus de sens physique précis : il faut un calcul de champ proche (couplage entre ouvertures).""",
    ["Champ lointain", "Friis"])
