from commun import Fichier

F = Fichier("SE_N7_VHDL", "n7", "N7 — Décrire du matériel en VHDL", page=41)

c = F.chapitre("cours", "Questions de cours")

c.q("c1", r"""Que fait réellement une description VHDL synthétisée sur un FPGA ?""",
    [r"Elle décrit un circuit : les instructions hors process fonctionnent toutes en parallèle", r"Elle est exécutée instruction par instruction par un processeur",
     r"Elle est compilée en langage C", r"Elle ne sert qu'à la simulation"],
    0, r"""VHDL est un langage de **description de matériel** : chaque instruction concurrente devient des portes et des fils qui fonctionnent simultanément. Même un process, dont les instructions se lisent en séquence, décrit un circuit (combinatoire ou à bascules). Il faut donc penser « schéma » avant d'écrire du code.""",
    ["VHDL"])

c.q("c2", r"""Quelles sont les trois parties d'une description VHDL ?""",
    [r"Bibliothèques, entité, architecture", r"Déclarations, main, fonctions", r"Entrées, sorties, horloge", r"Process, signaux, variables"],
    0, r"""**Bibliothèques** (`ieee.std_logic_1164`, `ieee.numeric_std`), **entité** (les ports d'entrée/sortie : la boîte noire), **architecture** (le comportement ou la structure : relations entre entrées et sorties).""",
    ["VHDL"])

c.q("c3", r"""Dans un process, quelle est la différence entre un **signal** (`<=`) et une **variable** (`:=`) ?""",
    [r"Le signal prend sa nouvelle valeur à la fin du process ; la variable est mise à jour immédiatement", r"La variable prend sa valeur à la fin du process ; le signal immédiatement",
     r"Aucune, ce sont deux notations équivalentes", r"Une variable est visible dans toute l'architecture"],
    0, r"""Un **signal** est un fil global à l'architecture : dans un process, l'affectation est « programmée » et n'a lieu qu'à la fin du process. Lire le signal juste après l'avoir affecté donne donc l'**ancienne** valeur. Une **variable** est locale au process et change immédiatement, comme en programmation classique.""",
    ["Signal et variable"])

c.q("c4", r"""Règles d'un process **combinatoire** correct ?""",
    [r"Tous les signaux lus figurent dans la liste de sensibilité", r"Chaque sortie est affectée dans toutes les branches (sinon un verrou involontaire est créé)",
     r"La liste de sensibilité ne contient que l'horloge", r"On utilise `rising_edge`"],
    [0, 1], r"""Un process combinatoire doit être réévalué dès qu'une entrée change : **tout signal lu** va dans la liste. Et si une sortie n'est pas affectée dans un cas (`if` sans `else`, `case` incomplet), elle doit garder sa valeur : la synthèse crée un **latch** (mémoire), ce qui n'est plus combinatoire. D'où les `when others =>` et les valeurs par défaut.""",
    ["Process combinatoire"], multiple=True)

c.q("c5", r"""Process **synchrone** avec reset **asynchrone**. Que met-on dans la liste de sensibilité ?""",
    [r"`clk` et `reset` seulement", r"`clk` seulement", r"Tous les signaux lus dans le process", r"`reset` seulement"],
    0, r"""Le process ne doit réagir qu'au front d'horloge, sauf le reset asynchrone qui agit immédiatement : `process(clk, reset)`. Les autres signaux (données, `enable`, reset synchrone) sont lus **au front**, dans `if rising_edge(clk)` : ils n'ont pas à figurer dans la liste. Oublier `reset` : le simulateur n'y réagirait qu'au front suivant.""",
    ["Process synchrone"])

c.q("c6", r"""Pourquoi utiliser `unsigned` (ou `signed`) plutôt que `std_logic_vector` pour un compteur ?""",
    [r"`std_logic_vector` n'a pas d'opérateurs arithmétiques (`+`, `*`) ; `unsigned` en a (bibliothèque `numeric_std`)", r"`unsigned` prend moins de bascules",
     r"`std_logic_vector` n'accepte pas plus de 8 bits", r"Il n'y a aucune différence"],
    0, r"""`std_logic_vector` est un simple paquet de bits, sans interprétation numérique. Dès qu'on calcule, on passe en `unsigned`/`signed` de `ieee.numeric_std` (conversions `to_integer`, `to_unsigned`, `resize`). Le matériel produit est le même : c'est une question d'interprétation des bits.""",
    ["Types VHDL"])

c.q("c7", r"""Avec `numeric_std`, quelle est la taille du résultat d'une **addition** et d'une **multiplication** de deux `unsigned` de 8 bits ?""",
    [r"Addition : 8 bits ; multiplication : 16 bits", r"Addition : 9 bits ; multiplication : 16 bits", r"Addition : 8 bits ; multiplication : 8 bits", r"Addition : 16 bits ; multiplication : 64 bits"],
    0, r"""L'addition rend **la même taille** que ses opérandes : la retenue est perdue. Pour la garder, on agrandit **avant** : `resize(a, 9) + resize(b, 9)`. La multiplication rend la **somme des tailles** (8 + 8 = 16), ce qui contient toujours le résultat.""",
    ["Types VHDL"])

e = F.chapitre("exos", "Exercices", page=43)

e.q("e1", r"""Compléter la liste de sensibilité et le type de `counter` :
```vhdl
signal counter : ..........;
process(..........)
begin
  if reset = '1' then
    counter <= "0000";
  elsif rising_edge(clk) then
    if up_down = '1' then
      counter <= counter - 1;
    else
      counter <= counter + 1;
    end if;
  end if;
end process;
```""",
    [r"`process(clk, reset)` et `unsigned(3 downto 0)`", r"`process(clk, reset, up_down)` et `std_logic_vector(3 downto 0)`",
     r"`process(clk)` et `integer`", r"`process(up_down)` et `unsigned(3 downto 0)`"],
    0, r"""**Séquentiel synchrone** (`rising_edge`) avec reset **asynchrone** (testé avant et hors du front) : liste `(clk, reset)`. `up_down` n'est lu qu'au front : il n'est pas dans la liste.
`counter` reçoit `"0000"` : un vecteur de 4 bits, sur lequel on calcule (`+ 1`, `- 1`) : `unsigned(3 downto 0)`. En `std_logic_vector`, `counter + 1` ne compilerait pas.""",
    ["Process synchrone", "Types VHDL"])

e.q("e2", r"""Dans le code ci-dessous, le reset est-il synchrone ou asynchrone, et que fait `en` ?
```vhdl
process(clk)
begin
  if rising_edge(clk) then
    if rst = '1' then
      q <= (others => '0');
    elsif en = '1' then
      q <= q + 1;
    end if;
  end if;
end process;
```""",
    [r"Reset synchrone ; `en` autorise le comptage (sinon `q` garde sa valeur)", r"Reset asynchrone ; `en` est une seconde horloge",
     r"Reset synchrone ; `en` remet le compteur à zéro", r"Ce code est combinatoire"],
    0, r"""`rst` est testé **à l'intérieur** de `rising_edge(clk)` : il n'agit qu'au front, c'est un reset **synchrone** (d'où la liste réduite à `clk`). `en` est une autorisation : si elle vaut 0, aucune affectation n'a lieu et `q` garde sa valeur (c'est voulu ici, puisque `q` est un registre).""",
    ["Process synchrone"])

e.num("e3", r"""On écrit `tmp <= a * b;` avec `a` et `b` de type `unsigned(3 downto 0)`. Combien de bits doit avoir `tmp` ?""",
      8, r"""Multiplication : somme des tailles, $4+4=8$ bits. Le plus grand produit, $15\times15=225$, tient bien sur 8 bits (max 255).""",
      tol=0, notions=["Types VHDL"])

e.q("e4", r"""`A` et `B` sont des `signed(9 downto 0)` et `C` un `signed(19 downto 0)`. Quelle affectation est correcte pour l'addition ?""",
    [r"`C <= resize(A, C'length) + resize(B, C'length);`", r"`C <= A + B;`", r"`C <= resize(A + B, C'length);` (équivalent et sans perte)", r"`C <= A * B + 0;`"],
    0, r"""`A + B` rend 10 bits : on ne peut pas l'affecter à 20 bits (erreur de taille), et l'éventuelle retenue serait perdue. Il faut agrandir **avant** l'addition. `resize(A + B, …)` agrandit après coup : la retenue est déjà perdue, ce n'est pas équivalent. (Pour `A * B`, la taille est 20 bits directement.)""",
    ["Types VHDL"])

e.q("e5", r"""Que fait ce process (`a` et `b` sont des signaux) ?
```vhdl
process(clk)
begin
  if rising_edge(clk) then
    a <= b;
    b <= a;
  end if;
end process;
```""",
    [r"Il échange `a` et `b` à chaque front", r"`a` et `b` prennent tous les deux l'ancienne valeur de `b`", r"`a` et `b` prennent tous les deux l'ancienne valeur de `a`", r"Il ne compile pas"],
    0, r"""Les signaux ne sont mis à jour qu'à la fin du process : `b <= a` lit l'**ancienne** valeur de `a`. Les deux affectations utilisent donc les valeurs d'avant le front : échange. En matériel : deux bascules croisées. Avec des **variables**, on obtiendrait la proposition B.""",
    ["Signal et variable"])

e.q("e6", r"""Que produit la synthèse pour ce process ?
```vhdl
process(sel, a)
begin
  if sel = '1' then
    s <= a;
  end if;
end process;
```""",
    [r"Un verrou (latch) : `s` garde sa valeur quand `sel = '0'`", r"Un multiplexeur purement combinatoire", r"Une bascule D sur front montant de `sel`", r"Une porte ET entre `sel` et `a`"],
    0, r"""Quand `sel = '0'`, `s` n'est pas affecté : il doit **mémoriser** sa valeur, ce que la synthèse réalise avec un latch (sensible au niveau). C'est presque toujours une erreur dans un process qui se voulait combinatoire. Correction : ajouter `else s <= '0';` (ou une valeur par défaut avant le `if`).""",
    ["Process combinatoire"])

e.q("e7", r"""Le signal `CRI` est affecté dans un process synchrone **et** par une instruction concurrente `CRI <= '0' when ACTIF = '0' else '1';`. Que se passe-t-il ?""",
    [r"Conflit de pilotes : deux circuits commandent le même fil", r"La dernière affectation écrite gagne", r"L'instruction concurrente est ignorée", r"Le process est prioritaire"],
    0, r"""En matériel, chaque affectation est un circuit qui pilote le fil `CRI` : deux sorties reliées ensemble, c'est un court-circuit logique (valeur `'X'` en simulation, erreur à la synthèse). Règle : **un seul process (ou une seule instruction concurrente) par signal**.""",
    ["VHDL"])

e.num("e8", r"""Diviseur d'horloge : horloge de 100 MHz, variable `counter : integer range 0 to 9` incrémentée à chaque front, et `Clk10MHz <= '1'` pendant un seul cycle quand `counter = 9` (puis `counter := 0`). Période des impulsions produites (en ns) ?""",
      100, r"""Le compteur parcourt 0 à 9 : une impulsion d'un cycle tous les **10 cycles** de 10 ns, soit toutes les 100 ns (10 MHz). C'est un compteur modulo 10, impossible à obtenir avec des bascules T seules.""",
      unite="ns", tol=0, notions=["Diviseur de fréquence", "Process synchrone"])

e.q("e9", r"""Quelles lignes contiennent une **erreur** (dans un process, `Reset` de type `std_logic`, `counter` variable entière) ?""",
    [r"`if Reset = 1 then`", r"`counter = counter + 1;`", r"`counter := counter + 1;`", r"`if Reset = '1' then`"],
    [0, 1], r"""Un `std_logic` se compare à un **caractère** `'1'`, pas à l'entier `1`. Une variable s'affecte avec `:=` ; `=` est une comparaison (ligne sans effet, erreur de syntaxe en instruction). Ce sont les deux erreurs de la correction de l'annale 2019 SG1 D.6.""",
    ["Signal et variable", "Types VHDL"], multiple=True)

e.q("e10", r"""Dans une UAL, on écrit `Cmp := x"FFFFF";` pour une variable `signed(19 downto 0)`. Quelle valeur cela représente-t-il ?""",
    [r"$-1$", r"$1\,048\,575$", r"$-1\,048\,575$", r"$0$"],
    0, r"""`x"FFFFF"` = 20 bits à 1. En complément à 2 (type `signed`), tous les bits à 1 représentent $-1$ : la valeur signée vaut $(2^{20}-1)-2^{20}=-1$. En `unsigned`, ce serait $2^{20}-1=1\,048\,575$.""",
    ["Complément à 2", "Types VHDL"])

e.q("e11", r"""Compteur de secondes (00 à 59, horloge 1 Hz, reset asynchrone). On ajoute une autorisation `sw(0)` testée dans `rising_edge(clk)`. Faut-il ajouter `sw` à la liste de sensibilité ?""",
    [r"Non : `sw(0)` n'est lu qu'au front d'horloge", r"Oui : tout signal lu doit être dans la liste", r"Oui, sinon le compteur ne s'arrête pas", r"Il faut remplacer `clk` par `sw` dans la liste"],
    0, r"""La règle « tout signal lu dans la liste » vaut pour un process **combinatoire**. Dans un process synchrone, seuls `clk` et un éventuel reset asynchrone y figurent : le reste est échantillonné au front (comme l'entrée D d'une bascule). Même réponse pour un reset synchrone ajouté via `sw(1)`.""",
    ["Process synchrone"])
