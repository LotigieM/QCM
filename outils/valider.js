// Valide des fichiers QCM : structure (normaliserBanque de app.js), LaTeX (KaTeX), images présentes.
// Usage : node outils/valider.js banques/se/*.json
const fs = require("fs"), path = require("path");
const racine = path.resolve(__dirname, "..");
const app = fs.readFileSync(path.join(racine, "app.js"), "utf8");
const debut = app.indexOf("const optTexte"), fin = app.indexOf("/* ---------- identité des questions");
const LETTRES = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
const normaliserBanque = new Function("LETTRES", app.slice(debut, fin) + "\nreturn normaliserBanque;")(LETTRES);
const katex = require(path.join(racine, "lib/katex/katex.min.js"));
let nErr = 0, nQ = 0;
const maths = (t) => (String(t ?? "").replace(/```[\s\S]*?```/g, "").match(/\$\$[\s\S]+?\$\$|\\\[[\s\S]+?\\\]|\\\([\s\S]+?\\\)|\$[^$\n]+?\$/g) || []);
for (const f of process.argv.slice(2)) {
  const d = JSON.parse(fs.readFileSync(f, "utf8"));
  let b;
  try { b = normaliserBanque(d, path.basename(f)); } catch (e) { console.log(f, "STRUCTURE", e.message); nErr++; continue; }
  const ids = new Set();
  for (const ch of b.chapitres) for (const q of ch.questions) {
    nQ++;
    if (ids.has(q.id)) { console.log(f, q.id, "id en double"); nErr++; } ids.add(q.id);
    const textes = [q.enonce, q.explication, q.legende, ...(q.choix || []), ch.titre];
    for (const t of textes) for (const m of maths(t)) {
      const disp = m.startsWith("$$") || m.startsWith("\\[");
      const src = m.startsWith("$$") ? m.slice(2, -2) : m.startsWith("$") ? m.slice(1, -1) : m.slice(2, -2);
      try { katex.renderToString(src, { displayMode: disp, throwOnError: true }); }
      catch (e) { console.log(f, q.id, "KaTeX :", e.message.slice(0, 160)); nErr++; }
    }
    // un $ isolé restant = maths mal fermées
    for (const t of textes) { const reste = String(t ?? "").replace(/```[\s\S]*?```/g, "").replace(/\$\$[\s\S]+?\$\$|\$[^$\n]+?\$/g, ""); if (reste.includes("$")) { console.log(f, q.id, "$ non apparié :", reste.slice(0, 80)); nErr++; } }
    for (const im of [q.image, q.imageExplication]) if (im && !fs.existsSync(path.join(racine, im))) { console.log(f, q.id, "image absente", im); nErr++; }
    if (q.choix && new Set(q.choix).size !== q.choix.length) { console.log(f, q.id, "choix en double"); nErr++; }
    if (!q.explication) { console.log(f, q.id, "sans explication"); nErr++; }
  }
}
console.log(`${nQ} questions, ${nErr} erreur(s)`);
process.exit(nErr ? 1 : 0);
