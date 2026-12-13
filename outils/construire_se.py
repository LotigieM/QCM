"""Génère les QCM de Systèmes électroniques : banques/se/*.json et banques/se/img/*.svg.

Usage : python3 outils/construire_se.py  (depuis la racine de l'application)
Nécessite latex + dvisvgm (TeX Live avec circuitikz et tikz-timing) pour les schémas.
"""
import importlib, json, os, re, subprocess, sys, tempfile, pathlib

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "outils" / "se"))
import commun  # noqa: E402

MODULES = ["qA1", "qA2", "qA3", "qA4", "qA5", "qA6", "qN1", "qN2", "qN3", "qN4", "qN5", "qN6", "qN7", "qN8"]


def compiler(nom, corps, img):
    cible = img / f"{nom}.svg"
    marque = img / ".empreintes.json"
    emp = json.loads(marque.read_text()) if marque.exists() else {}
    h = commun.empreinte(corps)
    if cible.exists() and emp.get(nom) == h:
        return None
    with tempfile.TemporaryDirectory() as t:
        tex = pathlib.Path(t) / "f.tex"
        tex.write_text(commun.source_complete(corps))
        r = subprocess.run(["latex", "-interaction=nonstopmode", "-halt-on-error", "f.tex"], cwd=t, capture_output=True, text=True, errors="replace")
        if r.returncode:
            log = (pathlib.Path(t) / "f.log").read_text(errors="replace")
            err = "\n".join(l for l in log.splitlines() if l.startswith("!") or l.startswith("l."))[:1500]
            return f"{nom} : erreur LaTeX\n{err}"
        r = subprocess.run(["dvisvgm", "--no-fonts", "--exact-bbox", "-o", str(cible), "f.dvi"], cwd=t, capture_output=True, text=True, errors="replace")
        if r.returncode:
            return f"{nom} : erreur dvisvgm {r.stderr[-500:]}"
    # agrandit l'affichage (les tailles en pt de LaTeX sont petites sur un écran) : largeur en px = 1,9 x pt
    s = cible.read_text()
    def agr(m):
        return f"{m.group(1)}='{float(m.group(2)) * 1.9:.1f}'"
    s = re.sub(r"\b(width|height)='([\d.]+)pt'", agr, s, count=2)
    cible.write_text(s)
    emp[nom] = h
    marque.write_text(json.dumps(emp, indent=0, sort_keys=True))
    return None


def main():
    os.chdir(RACINE)
    sortie = RACINE / "banques" / "se"
    img = sortie / "img"
    img.mkdir(parents=True, exist_ok=True)
    total = 0
    for m in MODULES:
        try:
            mod = importlib.import_module(m)
        except ModuleNotFoundError as e:
            if e.name == m:
                continue
            raise
        f = mod.F
        d = f.json()
        n = sum(len(c["questions"]) for c in d["chapitres"])
        total += n
        (sortie / f"{f.nom}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
        print(f"{f.nom}.json : {n} questions")
    erreurs = [e for e in (compiler(n, c, img) for n, c in commun.FIGURES.items()) if e]
    # schémas orphelins
    for p in img.glob("*.svg"):
        if p.stem not in commun.FIGURES:
            p.unlink()
    print(f"Total : {total} questions, {len(commun.FIGURES)} schémas")
    if erreurs:
        print("\n".join(erreurs))
        sys.exit(1)


if __name__ == "__main__":
    main()
