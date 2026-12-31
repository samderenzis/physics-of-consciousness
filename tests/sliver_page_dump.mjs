// Runs the page's own math on many settings and writes the results for test_sliver_page.py.  node sliver_page_dump.mjs page.html out.json
import fs from "fs";
const html = fs.readFileSync(process.argv[2], "utf8"), core = html.match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const m = new Function(core + ";return {N,SIZES,LEAPS,dice,world,members,settled,part,news,sliver}")();
const rows = [];
for (const kind of ["path", "home", "wild"]) for (const w of [0, .01, .05, .3, 1]) for (const seed of kind === "wild" ? [3, 4, 5] : [3]) {
  const P = m.world(kind, w, seed), pi = m.settled(P), h = m.news(P, pi);
  for (const arr of ["spread", "side", "scatter"]) for (const k of [...m.SIZES, 11]) {
    const keep = m.members(kind, arr, k, 1, []), s = m.sliver(P, pi, keep);
    const row = { kind, w, seed, arr, k, keep, h, mu: s.mu, ha: s.h };
    if (k === 6 || k === 25) { // let the light wander, and count the surprise that really turned up
      const r = m.dice(1000 + rows.length), pick = p => { let u = r(), j = 0; while (j < p.length - 1 && (u -= p[j]) > 0) j++; return j; };
      const at = new Map(keep.map((i, n) => [i, n])); let x = keep[0], last = 0, W = 0, A = 0, n = 0; const T = 60000;
      for (let t = 0; t < T; t++) { const y = pick(P[x]); W -= Math.log2(P[x][y]); x = y; if (at.has(y)) { A -= Math.log2(s.A[last][at.get(y)]); last = at.get(y); n++; } }
      row.simH = W / T; row.simA = n ? A / n : 0; row.simMu = n / T;
    }
    rows.push(row);
  }
}
fs.writeFileSync(process.argv[3], JSON.stringify(rows)); console.log(rows.length + " settings");
