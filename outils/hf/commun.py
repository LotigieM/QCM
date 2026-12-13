"""Outils communs aux générateurs de QCM de Ingénierie hyperfréquences.

Chaque module qXX.py construit un objet Fichier ; construire_se.py les écrit en JSON (format qcm-v1)
et compile les schémas (TikZ / circuitikz) en SVG dans banques/hf/img/.
Les id de questions sont la clé de la progression : NE JAMAIS les renommer.
"""
import hashlib

MATIERE = "Ingénierie hyperfréquences"
DOSSIER_IMG = "banques/hf/img"
FIGURES = {}  # nom -> source TikZ


def fig(nom, source):
    """Enregistre un schéma et renvoie son chemin (relatif à la racine de l'application)."""
    if nom in FIGURES and FIGURES[nom] != source:
        raise ValueError(f"figure {nom} définie deux fois avec des sources différentes")
    FIGURES[nom] = source
    return f"{DOSSIER_IMG}/{nom}.svg"


class Chapitre:
    def __init__(self, fichier, cid, titre, page=None):
        self.fichier, self.id, self.titre, self.page = fichier, cid, titre, page
        self.questions = []

    def _commun(self, qid, enonce, expl, notions, figure, fig_expl, legende, page):
        qid = f"{self.fichier.prefixe}-{qid}"
        if qid in self.fichier.ids:
            raise ValueError("id en double : " + qid)
        self.fichier.ids.add(qid)
        d = {"id": qid, "enonce": enonce.strip()}
        if figure:
            d["image"] = fig(f"{qid}", figure)
        if legende:
            d["legende"] = legende
        d["_expl"] = expl.strip()
        if fig_expl:
            d["image_explication"] = fig(f"{qid}-corr", fig_expl)
        if notions:
            d["notions"] = notions
        p = page or self.page or self.fichier.page
        if p:
            d["page"] = p
        return d

    def q(self, qid, enonce, choix, rep, expl, notions=None, figure=None, fig_expl=None,
          legende=None, multiple=False, melanger=True, page=None):
        d = self._commun(qid, enonce, expl, notions, figure, fig_expl, legende, page)
        if isinstance(rep, (int, str)):
            rep = [rep]
        rep = [("ABCDEFGH".index(r) if isinstance(r, str) else r) for r in rep]
        d["choix"] = choix
        d["reponses"] = rep
        if multiple or len(rep) > 1:
            d["type"] = "multiple"
        if not melanger:
            d["melanger"] = False
        d["explication"] = d.pop("_expl")
        self.questions.append(d)
        return d

    def num(self, qid, enonce, reponse, expl, unite=None, tol_rel=None, tol=None, notions=None,
            figure=None, fig_expl=None, legende=None, page=None):
        d = self._commun(qid, enonce, expl, notions, figure, fig_expl, legende, page)
        d["type"] = "numerique"
        d["reponse"] = reponse
        if tol is not None:
            d["tolerance"] = tol
        if tol_rel is not None:
            d["tolerance_rel"] = tol_rel
        if unite:
            d["unite"] = unite
        d["explication"] = d.pop("_expl")
        self.questions.append(d)
        return d


class Fichier:
    def __init__(self, nom, prefixe, titre, page=None, fiche="banques/hf/Fiches_HF.pdf"):
        self.nom, self.prefixe, self.titre, self.page, self.fiche = nom, prefixe, titre, page, fiche
        self.chapitres, self.ids = [], set()

    def chapitre(self, cid, titre, page=None):
        c = Chapitre(self, f"{self.prefixe}-{cid}", titre, page)
        self.chapitres.append(c)
        return c

    def json(self):
        return {
            "format": "qcm-v1", "matiere": MATIERE, "titre": self.titre, "fiche": self.fiche,
            "chapitres": [{"id": c.id, "titre": c.titre, "questions": c.questions} for c in self.chapitres if c.questions],
        }


PREAMBULE = r"""\documentclass[border=5pt]{standalone}
\usepackage[utf8]{inputenc}\usepackage[T1]{fontenc}
\usepackage{amsmath,amssymb}
\usepackage[european,straightvoltages]{circuitikz}
\usepackage{tikz-timing}
\usepackage{pgfplots}\pgfplotsset{compat=1.18}
\usetikzlibrary{calc,arrows.meta,automata,positioning,shapes.geometric,decorations.pathreplacing,patterns}
\ctikzset{bipoles/length=0.85cm}
\tikzset{every picture/.append style={font=\small}}
\tikzset{ff/.style={scale=1.6},gp/.style={scale=1.25}}
\tikzset{>={Stealth[length=2mm]}, ligne/.style={line width=1.6pt}, cote/.style={<->,thin}}
\begin{document}
"""


def source_complete(corps):
    return PREAMBULE + corps.strip() + "\n\\end{document}\n"


def empreinte(corps):
    return hashlib.sha1(source_complete(corps).encode()).hexdigest()[:12]
