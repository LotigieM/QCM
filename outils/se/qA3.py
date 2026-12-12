from commun import Fichier

F = Fichier("SE_A3_Filtres_actifs", "a3", "A3 — Filtres actifs à AOP", page=9)

FIG_SK = r"""
\begin{circuitikz}
\draw (5.6,0) node[op amp,noinv input up](A){};
\coordinate (b) at ($(A.+)+(-1.0,0)$);
\draw (b) to[R,l_=$R_2$,*-] ++(-1.8,0) coordinate(a) to[R,l_=$R_1$,*-o] ++(-1.8,0) node[left]{$V_{\mathrm{in}}$};
\draw (b) -- (A.+);
\draw (A.-) -- ++(-0.3,0) -- ++(0,-0.7) coordinate(f1) -- (f1 -| A.out) -- (A.out);
\draw (A.out) to[short,*-o] ++(0.5,0) node[right]{$V_{\mathrm{out}}$};
\draw (b) to[C,l_=$C_2$] ++(0,-1.8) node[ground]{};
\draw (a) to[C,l=$C_1$] ++(0,1.4) coordinate(c) -- (c -| A.out) -- (A.out);
\node[right] at ($(a)+(0.1,-0.3)$) {$V_a$};
\end{circuitikz}
"""
FIG_PB1 = r"""
\begin{circuitikz}
\draw (0,0) node[op amp](B){};
\draw (B.-) -- ++(-0.4,0) coordinate(n) to[R,l_=$R_1$,-o] ++(-1.8,0) node[left]{$v_e$};
\draw (n) -- ++(0,0.9) coordinate(t) to[R,l=$R_2$] (t -| B.out) -- (B.out);
\draw (t) -- ++(0,0.9) coordinate(t2) to[C,l=$C$] (t2 -| B.out) -- ++(0,-0.9);
\draw (B.+) -- ++(-0.4,0) node[ground]{};
\draw (B.out) to[short,-o] ++(0.4,0) node[right]{$v_s$};
\end{circuitikz}
"""
FIG_PBANDE = r"""
\begin{circuitikz}
\draw (0,0) node[left]{$V_1$} to[R,l=$R_{rh}$,o-] (1.5,0) to[C,l=$C_{rh}$] (2.8,0) coordinate(n);
\draw (3.8,-0.5) node[op amp](A){};
\draw (n) |- (A.-); \draw (A.+) -- ++(-0.3,0) -- ++(0,-0.5) node[ground]{};
\draw (n) -- ++(0,0.8) coordinate(t) to[R,l=$R_{fh}$] (t -| A.out) -- (A.out);
\draw (A.out) to[R,l=$R_{rl}$] ++(1.6,0) coordinate(n2);
\draw (7.9,-1) node[op amp](B){};
\draw (n2) |- (B.-); \draw (B.+) -- ++(-0.3,0) -- ++(0,-0.5) node[ground]{};
\draw (n2) -- ++(0,0.8) coordinate(u) to[R,l=$R_{fl}$] (u -| B.out) -- (B.out);
\draw (u) -- ++(0,0.9) coordinate(u2) to[C,l=$C_{fl}$] (u2 -| B.out) -- ++(0,-0.9);
\draw (B.out) to[short,-o] ++(0.5,0) node[right]{$V_0$};
\end{circuitikz}
"""
FIG_NIC = r"""
\begin{circuitikz}
\draw (2.2,0) node[op amp,noinv input up](A){};
\coordinate (e) at ($(A.+)+(-1.3,0)$); \draw (e) -- (A.+); \draw (e) to[short,*-o] ++(-0.9,0) node[left]{$e$};
\draw (e) -- ++(0,1.0) coordinate(t) to[R,l=$R_h$] (t -| A.out) -- (A.out);
\draw (A.-) -- ++(-0.3,0) -- ++(0,-0.9) coordinate(g) to[R,l_=$R_g$] ++(0,-1.2) node[ground]{};
\draw (g) to[R,l_=$R_h$,*-] (g -| A.out) -- (A.out);
\draw[->,>={Stealth}] ($(e)+(-0.8,0.2)$) -- node[above]{$i$} ($(e)+(-0.2,0.2)$);
\end{circuitikz}
"""
FIG_BODE = r"""
\begin{tikzpicture}[xscale=1.3,yscale=0.045,font=\footnotesize,>={Stealth}]
\draw[->] (0,0) -- (5.6,0) node[right]{$\log\omega$};
\draw[->] (0,-66) -- (0,15) node[above]{$G_{\mathrm{dB}}$};
\draw[thick,dashed] (2,0) -- (5,-60);
\draw[thick] (0,0) -- (2,0) -- (3.5,-60);
\draw[densely dotted] (2,0) -- (2,-66) node[below]{$\omega_0$};
\node[above right] at (4.2,-40) {ordre 1 : $-20$ dB/déc};
\node[right] at (3.5,-60) {ordre 2 : $-40$ dB/déc};
\end{tikzpicture}
"""

c = F.chapitre("cours", "Questions de cours")

c.q("c1", r"""Quelle est la pente asymptotique du gain d'un filtre passe-bas d'ordre $n$ au-delà de sa coupure ?""",
    [r"$-20n$ dB/décade", r"$-6n$ dB/décade", r"$-20$ dB/décade quel que soit $n$", r"$-10n$ dB/décade"],
    0, r"""Chaque pôle apporte $-20$ dB/décade (soit $-6$ dB/octave). Un ordre $n$ donne $-20n$ dB/décade : loin de la coupure, l'atténuation vaut environ $20n\log(f/f_c)$ dB. Attention : $-6n$ dB, c'est **par octave** (fréquence doublée), pas par décade.""",
    ["Ordre d'un filtre", "Bode"], figure=FIG_BODE)

c.q("c2", r"""Quelles affirmations sur le passe-bas de **Butterworth** d'ordre 2 sont vraies ?""",
    [r"$Q=1/\sqrt2$ (amortissement $m=1/\sqrt2$)", r"Le gain vaut $-3$ dB à $f_0$", r"C'est la réponse la plus plate dans la bande passante sans surtension",
     r"$Q=1/2$", r"Le gain vaut $+3$ dB à $f_0$ (résonance)"],
    [0, 1, 2], r"""Pour $H=\frac{1}{s^2+s/Q+1}$, en $\omega=\omega_0$ ($s=j$) : $|H|=Q$. Avec $Q=1/\sqrt2$, $|H(j\omega_0)|=0{,}707$, soit $-3$ dB : $f_0$ est aussi la fréquence de coupure.
C'est le plus grand $Q$ sans surtension : la réponse est **maximalement plate**. $Q=1/2$ correspond à deux pôles réels confondus (cas du Sallen-Key à composants égaux), plus « mou ».""",
    ["Butterworth", "Second ordre"], multiple=True)

c.q("c3", r"""Une fonction de transfert s'écrit $H(j\omega)=\dfrac{H_0}{1+a_1\,j\omega+a_2\,(j\omega)^2}$. Comment identifier $\omega_0$ et $Q$ ?""",
    [r"$\omega_0=\dfrac{1}{\sqrt{a_2}}$ et $Q=\dfrac{1}{a_1\omega_0}$", r"$\omega_0=\dfrac{1}{a_2}$ et $Q=a_1\omega_0$",
     r"$\omega_0=\sqrt{a_2}$ et $Q=\dfrac{a_1}{\omega_0}$", r"$\omega_0=\dfrac{1}{a_1}$ et $Q=\sqrt{a_2}$"],
    0, r"""Forme canonique : $1+\frac{1}{Q}\frac{j\omega}{\omega_0}+\big(\frac{j\omega}{\omega_0}\big)^2$. Par identification $a_2=\frac{1}{\omega_0^2}$ et $a_1=\frac{1}{Q\omega_0}$, d'où $\omega_0=1/\sqrt{a_2}$ et $Q=\frac{1}{a_1\omega_0}=\frac{\sqrt{a_2}}{a_1}$.
Le gain statique est $H(0)=H_0$. Notation des TD : $s^2+ds+1$ avec $d=1/Q=2m$.""",
    ["Forme canonique", "Second ordre"])

c.q("c4", r"""Pour vérifier une fonction de transfert de filtre, on regarde les limites $\omega\to0$ et $\omega\to\infty$. Que deviennent les condensateurs ?""",
    [r"$\omega\to0$ : circuits ouverts", r"$\omega\to\infty$ : courts-circuits", r"$\omega\to0$ : courts-circuits", r"$\omega\to\infty$ : circuits ouverts"],
    [0, 1], r"""$Z_C=\frac{1}{jC\omega}$ : infinie en continu (le condensateur bloque, **circuit ouvert**) et nulle en haute fréquence (**court-circuit**). Pour une bobine $Z_L=jL\omega$, c'est l'inverse.
Exemple : dans le Sallen-Key passe-bas, à $\omega\to0$ il ne reste que $R_1,R_2$ et le suiveur, gain 1 ; à $\omega\to\infty$, $C_2$ court-circuite l'entrée + à la masse, gain 0.""",
    ["Méthode", "Impédances complexes"], multiple=True)

c.q("c5", r"""Pourquoi peut-on cascader un passe-haut actif et un passe-bas actif (à AOP) en **multipliant** simplement leurs fonctions de transfert ?""",
    [r"Parce que la sortie d'un AOP idéal a une impédance nulle : le second étage ne charge pas le premier",
     r"Parce que les deux filtres ont la même fréquence de coupure", r"Parce que les filtres passifs se multiplient toujours",
     r"Parce que l'AOP a un gain infini"],
    0, r"""Avec des filtres **passifs** (RC), le second étage tire du courant sur le premier et modifie sa fonction de transfert : on ne peut pas multiplier les $H$. Avec un AOP, la sortie de chaque étage est une source de tension parfaite ($Z_s=0$) : le premier étage n'est pas affecté par l'impédance d'entrée du second, donc $H=H_1H_2$.""",
    ["Mise en cascade", "Impédance de sortie"])

c.q("c6", r"""Filtre de Sallen-Key passe-bas à gain unité (schéma). Quel est son facteur de qualité quand $R_1=R_2$ et $C_1=C_2$ ?""",
    [r"$Q=\frac12$", r"$Q=\frac{1}{\sqrt2}$", r"$Q=1$", r"$Q=2$"],
    0, r"""$H(j\omega)=\dfrac{1}{1+j\omega C_2(R_1+R_2)-\omega^2R_1R_2C_1C_2}$, donc $\omega_0=\frac{1}{\sqrt{R_1R_2C_1C_2}}$ et $\frac1Q=\omega_0C_2(R_1+R_2)$.
Avec $R_1=R_2=R$, $C_1=C_2=C$ : $\omega_0=\frac{1}{RC}$ et $\frac1Q=\frac{1}{RC}\,C\,2R=2$, donc $Q=\frac12$ (pôles doubles). Pour un Butterworth il faut $C_1=2C_2$.""",
    ["Sallen-Key"], figure=FIG_SK)

c.q("c7", r"""Dans le Sallen-Key passe-bas (schéma) avec $R_1=R_2$, on a $d=\frac1Q=2\sqrt{\dfrac{C_2}{C_1}}$. Pour **augmenter** $Q$ (réponse plus « pointue »), il faut :""",
    [r"augmenter $C_1$ (vers la sortie) par rapport à $C_2$ (vers la masse)", r"augmenter $C_2$ par rapport à $C_1$",
     r"augmenter $R_1$ seulement", r"$Q$ ne dépend que des résistances"],
    0, r"""$Q=\frac12\sqrt{\frac{C_1}{C_2}}$ : il croît avec le rapport $C_1/C_2$. $C_1$, relié à la sortie, crée la réaction positive qui « relève » le gain autour de $f_0$. Les deux condensateurs ne jouent donc pas le même rôle : ne pas les échanger (le corrigé d'annale 2019 SG3 les inverse).""",
    ["Sallen-Key", "Facteur de qualité"], figure=FIG_SK)

c.q("c8", r"""Passe-bande canonique $H=\dfrac{A\,s/Q}{s^2+s/Q+1}$ avec $s=j\omega/\omega_0$. Que valent la largeur de bande à $-3$ dB $\Delta\omega$ et le gain maximal ?""",
    [r"$\Delta\omega=\omega_0/Q$ et $|H(j\omega_0)|=A$", r"$\Delta\omega=Q\omega_0$ et $|H(j\omega_0)|=A$",
     r"$\Delta\omega=\omega_0/Q$ et $|H(j\omega_0)|=AQ$", r"$\Delta\omega=\omega_0$ et $|H(j\omega_0)|=1$"],
    0, r"""En $s=j$ : $s^2+1=0$, il reste $H=\frac{A\,j/Q}{j/Q}=A$. La bande passante à $-3$ dB vaut $\Delta\omega=\omega_0/Q$ : plus $Q$ est grand, plus le filtre est sélectif.""",
    ["Passe-bande", "Facteur de qualité"])

e = F.chapitre("exos", "Exercices", page=10)

e.num("e1", r"""Un perturbateur à $f=1\ \mathrm{kHz}$ doit être atténué par un passe-bas d'ordre 2 de fréquence de coupure $f_c=125\ \mathrm{Hz}$. Atténuation approximative (asymptotique) en dB ?""",
      36.1, r"""Loin de la coupure, un ordre 2 atténue de $40\log\frac{f}{f_c}$ dB : $40\log\frac{1000}{125}=40\log8=40\times0{,}903\approx36{,}1$ dB.
(Trois octaves à $-12$ dB/octave donnent le même résultat.)""",
      unite="dB", tol=0.5, notions=["Ordre d'un filtre", "Bode"])

e.num("e2", r"""Passe-bas actif du premier ordre (schéma) : $R_1=10\ \mathrm{k\Omega}$, $R_2=15\ \mathrm{k\Omega}$, $C=10\ \mathrm{nF}$. Fréquence de coupure à $-3$ dB (en Hz) ?""",
      1061, r"""Inverseur généralisé avec $Z_2=R_2\parallel\frac{1}{jC\omega}$ : $H=-\dfrac{R_2/R_1}{1+jR_2C\omega}$.
Gain statique $-1{,}5$ ; coupure $f_c=\dfrac{1}{2\pi R_2C}=\dfrac{1}{2\pi\times15\cdot10^3\times10^{-8}}\approx1061$ Hz. $R_1$ ne fixe que le gain, pas la coupure.""",
      unite="Hz", tol_rel=0.02, notions=["Premier ordre"], figure=FIG_PB1)

e.num("e3", r"""Sallen-Key passe-bas (schéma) avec $R_1=R_2=10\ \mathrm{k\Omega}$ et $C_1=C_2=150\ \mathrm{nF}$. Fréquence propre $f_0$ (en Hz) ?""",
      106.1, r"""$f_0=\dfrac{1}{2\pi\sqrt{R_1R_2C_1C_2}}=\dfrac{1}{2\pi RC}=\dfrac{1}{2\pi\times10^4\times1{,}5\cdot10^{-7}}\approx106$ Hz.
(C'est le dimensionnement du TP pour viser 100 Hz avec une résistance E12 de 10 kΩ ; $Q=\frac12$ ici.)""",
      unite="Hz", tol_rel=0.02, notions=["Sallen-Key"], figure=FIG_SK)

e.num("e4", r"""On veut un Sallen-Key passe-bas (schéma) de **Butterworth** ($d=\sqrt2$) à $f_0=16\ \mathrm{kHz}$, avec $R_1=R_2=100\ \mathrm{k\Omega}$. Sachant que $d=2\sqrt{C_2/C_1}$, que vaut $C_2$ (en pF) ?""",
      70.3, r"""$d=\sqrt2\Rightarrow\sqrt{C_2/C_1}=\frac{\sqrt2}{2}\Rightarrow C_1=2C_2$.
$\omega_0=\frac{1}{R\sqrt{C_1C_2}}\Rightarrow\sqrt{C_1C_2}=\frac{1}{2\pi\times16\cdot10^3\times10^5}\approx99{,}5$ pF. Or $\sqrt{C_1C_2}=\sqrt2\,C_2$, donc $C_2\approx70$ pF et $C_1\approx140$ pF.
Le corrigé officiel donne $C_1=70$ pF et $C_2=140$ pF : c'est inversé.""",
      unite="pF", tol_rel=0.02, notions=["Sallen-Key", "Butterworth"], figure=FIG_SK)

e.num("e5", r"""Sallen-Key passe-bas (schéma) avec $R_1=R_2$ et $C_1=4C_2$. Facteur de qualité $Q$ ?""",
      1, r"""$d=2\sqrt{C_2/C_1}=2\sqrt{1/4}=1$, donc $Q=1/d=1$. Comme $Q>1/\sqrt2$, la réponse présente une légère **surtension** près de $f_0$ ($|H(j\omega_0)|=Q=1$, soit 0 dB au lieu de −3 dB).""",
      tol=0.02, notions=["Sallen-Key", "Facteur de qualité"], figure=FIG_SK)

e.q("e6", r"""Un filtre a pour fonction de transfert $H(j\omega)=\dfrac{2}{1+0{,}002\,j\omega-10^{-6}\omega^2}$ ($\omega$ en rad/s). Que valent le gain statique, $\omega_0$ et $Q$ ?""",
    [r"$H_0=2$, $\omega_0=1000$ rad/s, $Q=0{,}5$", r"$H_0=2$, $\omega_0=10^6$ rad/s, $Q=500$",
     r"$H_0=2$, $\omega_0=1000$ rad/s, $Q=2$", r"$H_0=1$, $\omega_0=1000$ rad/s, $Q=0{,}5$"],
    0, r"""$-10^{-6}\omega^2=a_2(j\omega)^2$ avec $a_2=10^{-6}$ : $\omega_0=1/\sqrt{a_2}=1000$ rad/s.
$a_1=0{,}002=\frac{1}{Q\omega_0}\Rightarrow Q=\frac{1}{0{,}002\times1000}=0{,}5$. Gain statique $H(0)=2$ (passe-bas).""",
    ["Forme canonique"])

e.num("e7", r"""Passe-bas de Butterworth d'ordre 2, $H=\dfrac{1}{s^2+\sqrt2\,s+1}$ avec $s=j f/f_0$. Que vaut son gain en dB à $f=10f_0$ ?""",
      -40.0, r"""En $f=10f_0$ : $s=10j$, $s^2=-100$, donc $H=\dfrac{1}{-99+10\sqrt2\,j}$ et $|H|=\dfrac{1}{\sqrt{99^2+200}}=\dfrac{1}{\sqrt{10\,001}}\approx0{,}0100$.
$G=20\log0{,}01=-40$ dB : une décade au-dessus de $f_0$, on retrouve exactement l'asymptote à $-40$ dB/décade (pas de surtension pour Butterworth).""",
      unite="dB", tol=0.3, notions=["Butterworth", "Bode"])

e.num("e8", r"""Passe-bande obtenu en cascadant un passe-haut actif et un passe-bas actif du premier ordre (schéma), avec des condensateurs de 100 nF. Quelle résistance $R_{rh}$ (en kΩ) donne une coupure basse $f_b=20\ \mathrm{Hz}$ ?""",
      79.6, r"""Premier étage : inverseur avec $Z_1=R_{rh}+\frac{1}{C_{rh}p}$, $Z_2=R_{fh}$ : $H_1=-\dfrac{R_{fh}}{R_{rh}}\dfrac{R_{rh}C_{rh}p}{1+R_{rh}C_{rh}p}$, passe-haut de coupure $\frac{1}{2\pi R_{rh}C_{rh}}$.
$R_{rh}=\dfrac{1}{2\pi f_bC_{rh}}=\dfrac{1}{2\pi\times20\times10^{-7}}\approx79{,}6\ \mathrm{k\Omega}$ (et $R_{fh}=R_{rh}$ pour un gain 1). Les deux inverseurs en cascade donnent un gain $+1$ dans la bande.""",
      unite="kΩ", tol_rel=0.02, notions=["Passe-bande", "Mise en cascade"], figure=FIG_PBANDE)

e.num("e9", r"""Même filtre passe-bande (coupure basse 20 Hz, coupure haute 20 kHz, gain 1 dans la bande). Gain en dB à $f=2\ \mathrm{Hz}$ ?""",
      -20.0, r"""À 2 Hz, le passe-bas est transparent ($f\ll20$ kHz). Le passe-haut du premier ordre donne
$$|H|=\frac{f/f_b}{\sqrt{1+(f/f_b)^2}}=\frac{0{,}1}{\sqrt{1{,}01}}\approx0{,}0995\ \Rightarrow\ G\approx-20{,}0\ \mathrm{dB}$$
Une décade sous la coupure : $-20$ dB (pente $+20$ dB/décade du premier ordre).""",
      unite="dB", tol=0.3, notions=["Passe-bande", "Bode"], figure=FIG_PBANDE)

e.num("e10", r"""On doit atténuer d'au moins 50 dB un signal parasite à 1 kHz avec un passe-bas de coupure 100 Hz (en raisonnant sur les asymptotes). Quel ordre minimal faut-il ?""",
      3, r"""Une décade au-dessus de la coupure, un ordre $n$ atténue de $20n$ dB. Il faut $20n\ge50$, soit $n\ge2{,}5$ : ordre **3** (60 dB). Un ordre 2 ne donne que 40 dB.""",
      tol=0, notions=["Ordre d'un filtre"])

e.q("e11", r"""Convertisseur d'impédance négative (schéma) : AOP idéal en régime linéaire, deux résistances $R_h$ égales. Quelle est l'impédance d'entrée $Z_e=e/i$ ?""",
    [r"$Z_e=-R_g$", r"$Z_e=R_g$", r"$Z_e=R_g+R_h$", r"$Z_e=-R_h$"],
    0, r"""$V^-=V^+=e$ et pont diviseur sur la sortie : $e=v_s\frac{R_g}{R_g+R_h}\Rightarrow v_s=e\big(1+\frac{R_h}{R_g}\big)$.
Courant entrant par le haut : $i=\dfrac{e-v_s}{R_h}=\dfrac{-eR_h/R_g}{R_h}=-\dfrac{e}{R_g}$, donc $Z_e=-R_g$.
Une **résistance négative** fournit de l'énergie : branchée en série dans un circuit RLC, elle compense ses pertes (augmente $Q$), ou le fait osciller si elle les dépasse.""",
    ["NIC"], figure=FIG_NIC)

e.num("e12", r"""Le NIC précédent ($-R_g$) est placé en série dans un circuit RLC série ($R_0=50\ \Omega$, $L_0=10\ \mathrm{mH}$, $C_0=100\ \mathrm{nF}$), avec $R_g=40\ \Omega$. La résistance totale est $R_0-R_g$ et $Q=\dfrac{1}{R_0-R_g}\sqrt{\dfrac{L_0}{C_0}}$. Que vaut $Q$ ?""",
      31.6, r"""$\sqrt{L_0/C_0}=\sqrt{10^{-2}/10^{-7}}=\sqrt{10^5}\approx316\ \Omega$ et $R_0-R_g=10\ \Omega$ : $Q\approx31{,}6$.
Sans NIC on aurait $Q=316/50\approx6{,}3$ : la résistance négative a rendu le filtre 5 fois plus sélectif. Si $R_g>R_0$, la résistance totale devient négative et le circuit **oscille** (instable).""",
      tol_rel=0.02, notions=["NIC", "Facteur de qualité"])
