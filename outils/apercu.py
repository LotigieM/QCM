"""Planche d'aperçu des schémas (PNG via Chrome headless). Usage : python3 outils/apercu.py prefixe sortie.png"""
import sys, pathlib, subprocess
racine = pathlib.Path(__file__).resolve().parent.parent
pref, out = sys.argv[1], sys.argv[2]
imgs = sorted((racine / "banques" / ("hf" if pref.startswith("h") else "se") / "img").glob(pref + "*.svg"))
html = "<html><body style='margin:0;font:12px sans-serif;background:#fff'>" + "".join(
    f"<div style='display:inline-block;margin:6px;border:1px solid #ccc;vertical-align:top'><div>{p.stem}</div><img src='{p.as_uri()}' style='max-width:560px'></div>" for p in imgs) + "</body></html>"
h = pathlib.Path("/tmp/apercu.html"); h.write_text(html)
subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", f"--screenshot={out}", "--window-size=" + sys.argv[3] if len(sys.argv) > 3 else "--window-size=1200,900", h.as_uri()], capture_output=True, timeout=60)
print(len(imgs), "schémas")
