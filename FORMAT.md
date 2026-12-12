# Format des fichiers QCM (`qcm-v1`)

Un fichier QCM est un fichier **JSON** encodé en **UTF-8**, d'extension `.json`.
Un fichier = **un QCM**, découpé en un ou plusieurs chapitres.

**La matière se choisit à l'import** (matière existante ou nouvelle) : une matière
peut contenir autant de fichiers QCM que l'on veut. Le champ `matiere` du fichier
sert seulement à présélectionner la bonne matière.
Réimporter un fichier **du même nom** dans la même matière le **remplace** (mise à jour).

Exemple complet : [`exemples/exemple.json`](exemples/exemple.json).

## Structure

```json
{
  "format": "qcm-v1",
  "matiere": "Modélisation",
  "titre": "QCM — Graphes et flots",
  "chapitres": [
    {
      "id": "ch1",
      "titre": "Chapitre 1 — Graphes",
      "questions": [
        {
          "id": "ch1-q1",
          "enonce": "Texte de la question (LaTeX autorisé : $x^2$)",
          "choix": ["Proposition A", "Proposition B", "Proposition C"],
          "reponses": [0],
          "explication": "Affichée dans la correction, en fin de session."
        }
      ]
    }
  ]
}
```

### Racine

| Champ       | Obligatoire | Description |
|-------------|-------------|-------------|
| `format`    | non         | Toujours `"qcm-v1"` (sert de repère pour les versions futures). |
| `matiere`   | non         | Matière proposée par défaut à l'import (`"DSI"`, `"SE"`, `"CIP"`, `"HF"`, `"Modélisation"`…). Le choix final se fait dans le site. |
| `titre`     | conseillé   | Nom du QCM affiché dans la liste de la matière. À défaut : nom du fichier. |
| `chapitres` | oui         | Liste de chapitres (au moins un). |
| `fiche`     | non         | Chemin de la fiche PDF, **relatif au dossier QCM** (ex. `"../Modélisation/Fiches_Modelisation.pdf"`). Sert au lien « Voir la fiche » de la correction. |

### Chapitre

| Champ       | Obligatoire | Description |
|-------------|-------------|-------------|
| `id`        | non         | Identifiant libre du chapitre. |
| `titre`     | oui         | Affiché sous le QCM ; on peut cocher/décocher chaque chapitre (LaTeX autorisé). |
| `questions` | oui         | Liste de questions (au moins une). |
| `fiche`, `page` | non     | Fiche et page par défaut pour les questions du chapitre. |
| `notions`   | non         | Notions par défaut pour les questions du chapitre (voir ci-dessous). |

### Question

| Champ         | Obligatoire | Description |
|---------------|-------------|-------------|
| `enonce`      | oui         | Texte de la question. |
| `choix`       | oui         | Au moins 2 propositions (chaînes). |
| `reponses`    | oui         | Bonne(s) réponse(s) : **indices à partir de 0** (`[0, 2]`) **ou lettres** (`["A", "C"]`). Une seule valeur peut aussi s'écrire sans crochets (`1` ou `"B"`). |
| `type`        | non         | `"unique"` (boutons radio) ou `"multiple"` (cases à cocher). Par défaut : `"multiple"` s'il y a plusieurs bonnes réponses, sinon `"unique"`. Mettre `"multiple"` sur une question à une seule bonne réponse pour ne pas révéler le nombre de bonnes réponses. |
| `explication` | non         | Justification affichée à la correction. |
| `melanger`    | non         | `false` pour garder l'ordre des propositions (utile pour « Aucune des réponses ci-dessus »). Défaut : `true`. |
| `id`          | conseillé   | Identifiant **stable** de la question (ex. `"bode-a-q3"`). La progression de révision y est rattachée : le garder identique quand on régénère le fichier. |
| `notions`     | non         | Liste de notions travaillées (`["Bode", "Marge de phase"]`). Alimente les statistiques « par notion ». |
| `page`        | non         | Page de la fiche où la notion est expliquée. Avec un chemin de fiche (question, chapitre, fichier ou réglage de la matière dans le site), la correction affiche un lien qui ouvre le PDF à cette page. |
| `fiche`       | non         | Chemin de fiche propre à la question (remplace celui du chapitre / du fichier). |
| `image`       | non         | Schéma affiché sous l'énoncé : chemin **relatif au dossier QCM** (ex. `"modelisation/img/bode1.png"`) ou URL `data:`. |
| `svg`         | non         | Schéma SVG écrit directement dans le JSON (`"<svg …>…</svg>"`, guillemets internes en `'…'`). Les scripts sont retirés. |
| `legende`     | non         | Légende du schéma (LaTeX autorisé). |
| `image_explication`, `svg_explication` | non | Schéma affiché dans l'explication de la correction. |

### Question à réponse numérique

On tape une valeur au lieu de cocher des cases. Mettre `"type": "numerique"` et **pas** de `choix` :

| Champ           | Obligatoire | Description |
|-----------------|-------------|-------------|
| `reponse`       | oui         | Valeur attendue (nombre JSON, ex. `0.001`). |
| `tolerance`     | non         | Écart absolu accepté (ex. `0.5`). Défaut : 0 (valeur exacte). |
| `tolerance_rel` | non         | Écart relatif accepté (ex. `0.02` = ±2 %). Si les deux sont donnés, le plus large s'applique. |
| `unite`         | non         | Unité affichée à côté du champ (ex. `"dB"`, `"rad/s"`). |

La saisie accepte la virgule ou le point et la notation scientifique (`1,5e-3`).
Les champs `enonce`, `explication`, `notions`, `page`, `image`, `svg`… s'utilisent comme pour un QCM.

```json
{ "id": "bode-num-1", "type": "numerique",
  "enonce": "Gain statique en dB de $H(p)=\\dfrac{10}{1+p}$ ?",
  "reponse": 20, "tolerance": 0.5, "unite": "dB", "page": 12, "notions": ["Bode"] }
```

Exemple complet de tous ces champs : [`exemples/exemple_nouveautes.json`](exemples/exemple_nouveautes.json).

### Forme courte (un seul chapitre)

Pour un QCM sans découpage, on peut omettre `chapitres` :

```json
{ "matiere": "SE", "titre": "Ordonnancement", "questions": [ { "enonce": "…", "choix": ["…", "…"], "reponses": "A" } ] }
```

## Mise en forme du texte

Dans `enonce`, `choix`, `explication` et `titre` :

- **LaTeX** (rendu par KaTeX, fourni hors ligne) : `$…$` ou `\(…\)` en ligne, `$$…$$` ou `\[…\]` centré.
  Commandes non supportées par KaTeX : voir <https://katex.org/docs/supported.html>
  (pas de `\usepackage`, pas de macros persos de `fiches.sty` — les développer à la génération).
- `**gras**`, `` `code` `` et retours à la ligne `\n`.
- Bloc de code (VHDL, C…) : ` ```vhdl\n…\n``` ` — affiché en police à chasse fixe, sans rendu LaTeX à l'intérieur.
- Images dans le texte : `![légende](chemin/relatif.png)` (chemin relatif au dossier QCM).
- Le HTML n'est pas interprété (il s'affiche tel quel).

### ⚠️ Antislashs en JSON

En JSON, `\` est un caractère d'échappement : **chaque antislash LaTeX doit être doublé**.

| LaTeX voulu         | Dans le fichier JSON       |
|---------------------|----------------------------|
| `$\frac{a}{b}$`     | `"$\\frac{a}{b}$"`         |
| `\\` (saut de ligne de matrice) | `"\\\\"`       |
| guillemet `"`       | `"\""`                     |

Si l'import affiche « JSON invalide », c'est presque toujours un antislash non doublé.
Un script Python qui écrit le fichier avec `json.dump(..., ensure_ascii=False, indent=2)` s'en charge automatiquement.

## Correction et score

- Une question est **juste** seulement si l'ensemble coché est **exactement** l'ensemble des bonnes réponses. Une réponse numérique est juste si elle est dans la tolérance.
- Une question sans réponse compte faux.
- La correction n'apparaît qu'à la fin de la session.
- **Mode examen** : chronomètre, et barème avec points négatifs. Une question vaut 1 point, partagé entre ses bonnes cases. Chaque case cochée à tort retire la pénalité choisie (0 ; 0,25 ; 0,5 ou 1). Une question vaut au minimum −1, et 0 si elle est vide. Une réponse numérique fausse retire la pénalité.
- **Répétition espacée** : après chaque session, une question juste et marquée « Sûr » (ou sans confiance indiquée) revient de plus en plus tard (1, 2, 4, 8, 16 puis 32 jours). Juste mais « Hésitant » : elle ne monte pas. Juste mais « Deviné » ou fausse : elle revient dès la révision du jour.

## Générer des QCM depuis les fiches LaTeX

Conseils pour la génération (par Claude ou par script) à partir des fiches
`Fiches_DSI.tex`, `Fiches_SE.tex`, `Fiches_CIP.tex`, `Fiches_HF.tex`, `Fiches_Modelisation.tex` :

1. Un fichier par chapitre de cours (ex. `QCM_SE_pN4.json`, `titre` = titre du chapitre), avec `matiere` renseignée pour la présélection. Garder le même nom de fichier lors d'une régénération : le réimport remplace l'ancienne version.
2. À l'intérieur, un chapitre JSON par grande section de la fiche si l'on veut pouvoir les réviser séparément.
3. Donner à chaque question un `id` stable, des `notions` et la `page` de la fiche ; mettre `fiche` à la racine du fichier.
4. 3 à 5 propositions par question, distracteurs plausibles (erreurs classiques), `explication` qui renvoie à la notion de la fiche.
5. Remplacer les macros personnelles de `fiches.sty` par du LaTeX standard ; pas d'environnements (`itemize`, `tabular`…) dans les champs — utiliser `\n` et du texte.
6. Valider le fichier en l'important : les erreurs indiquent le chemin exact (`chapitres[2].questions[5] : …`).

## Bibliothèque intégrée (`banques/catalogue.json`)

Les fichiers placés dans `banques/<dossier>/` et listés dans `outils/matieres.json` sont publiés avec l'app :
`python3 outils/construire.py` écrit `banques/catalogue.json` (format `qcm-catalogue-v1` : matières → fichiers, version = empreinte du contenu, ressources à mettre en cache)
et met à jour `sw.js`. L'app installe et met à jour ces QCM automatiquement ; une matière supprimée par l'utilisateur n'est plus réinstallée.
Les chemins `image`/`fiche` d'un fichier de bibliothèque sont relatifs à la racine du site (ex. `banques/se/img/a1-c1.svg`, champ `image`).
