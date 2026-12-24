/* Entrer dans le métier de CPE — PDF à projeter (format 16/9, une question par page). */
(function () {
  "use strict";
  var base = (document.currentScript && document.currentScript.src || "").replace(/pdf\.js.*$/, "") || "assets/";
  var W = 297, H = 167, M = 16, pret = null;
  var ENCRE = [30, 36, 51], GRIS = [107, 113, 128], ACCENT = [180, 83, 42], NAVY = [31, 47, 82], LIGNE = [221, 213, 198];

  function script(src) {
    return new Promise(function (ok, ko) { var s = document.createElement("script"); s.src = src; s.onload = ok; s.onerror = function () { ko(new Error("PDF")); }; document.head.appendChild(s); });
  }
  function police(nom) {
    return fetch(base + "lib/" + nom).then(function (r) { if (!r.ok) throw new Error("police"); return r.arrayBuffer(); }).then(function (b) {
      var u = new Uint8Array(b), s = ""; for (var i = 0; i < u.length; i += 8192) s += String.fromCharCode.apply(null, u.subarray(i, i + 8192)); return btoa(s);
    });
  }
  function charger() {
    if (!pret) {
      pret = Promise.all([window.jspdf ? 0 : script(base + "lib/jspdf.umd.min.js"), police("noto-400Regular.ttf"), police("noto-700Bold.ttf")]);
      pret.catch(function () { pret = null; });
    }
    return pret;
  }
  // Caractères absents de la police (émojis…) : retirés, jamais remplacés par un signe faux
  function net(s) {
    return String(s || "").replace(/\r/g, "").replace(/\t/g, "  ").replace(/[\u202f\u2009]/g, "\u00a0").replace(/[\u200b-\u200f\ufe0f\ufeff]/g, "")
      .replace(/[^\n\u0020-\u024f\u0300-\u04ff\u1e00-\u1eff\u2010-\u2027\u2030-\u203a\u20ac\u2116\u2122\u2190-\u2193\u2212\u2260\u2264\u2265]/g, "");
  }
  function noms(eq) { return (eq.membres || []).map(function (m) { return (m.prenom + " " + m.nom).trim(); }).join(", "); }

  function creer(f, pied) {
    var d = new window.jspdf.jsPDF({ orientation: "landscape", unit: "mm", format: [W, H], compress: true });
    d.addFileToVFS("n.ttf", f[1]); d.addFont("n.ttf", "noto", "normal");
    d.addFileToVFS("b.ttf", f[2]); d.addFont("b.ttf", "noto", "bold");
    var c = { d: d, n: 0 };
    c.police = function (gras, t, coul) { d.setFont("noto", gras ? "bold" : "normal"); d.setFontSize(t); d.setTextColor.apply(d, coul || ENCRE); };
    c.lignes = function (txt, l) { var out = []; net(txt).split("\n").forEach(function (p) { if (!p.trim()) out.push(""); else out.push.apply(out, d.splitTextToSize(p, l)); }); return out; };
    c.haut = function (t) { return t * 0.3528 * 1.38; };
    c.ecrire = function (lg, x, y, t) { var h = c.haut(t); lg.forEach(function (l, i) { if (l) d.text(l, x, y + h * i + t * 0.3528); }); return y + h * lg.length; };
    c.page = function () { if (c.n++) d.addPage([W, H], "landscape"); };
    c.pieds = function () {
      for (var i = 2; i <= c.n; i++) { d.setPage(i); c.police(false, 9, GRIS); var p = c.lignes(pied, W - 2 * M - 25)[0] || ""; d.text(p, M, H - 7); d.text(i + " / " + c.n, W - M, H - 7, { align: "right" }); }
    };
    return c;
  }
  function couverture(c, a, sous, infos) {
    c.page(); var d = c.d;
    d.setFillColor.apply(d, NAVY); d.rect(0, 0, W, H, "F");
    c.police(true, 13, [242, 180, 143]); d.text("ATELIER " + a.n + " · ENTRER DANS LE MÉTIER DE CPE", M, 30);
    c.police(true, 34, [255, 255, 255]); var y = c.ecrire(c.lignes(a.titre, W - 2 * M), M, 38, 34) + 8;
    c.police(true, 19, [255, 255, 255]); y = c.ecrire(c.lignes(sous, W - 2 * M).slice(0, 4), M, y, 19) + 4;
    c.police(false, 15, [223, 227, 238]); infos.forEach(function (t) { if (t) y = c.ecrire(c.lignes(t, W - 2 * M).slice(0, 2), M, y, 15) + 1; });
  }
  function entete(c, q, suite) {
    c.page(); var d = c.d;
    d.setFillColor.apply(d, ACCENT); d.rect(0, 0, 5, H, "F");
    c.police(true, 11, ACCENT); d.text(net("ÉTAPE " + q.e + " · " + q.et.toUpperCase() + (suite ? " (SUITE)" : "")), M, 14);
    c.police(true, 17); var y = c.ecrire(c.lignes(q.q, W - 2 * M), M, 18, 17) + 1;
    if (q.d && !suite) { c.police(false, 11, GRIS); y = c.ecrire(c.lignes(q.d.join("  ·  "), W - 2 * M).slice(0, 4), M, y, 11) + 1; }
    d.setDrawColor.apply(d, LIGNE); d.setLineWidth(.4); d.line(M, y + 2, W - M, y + 2);
    return y + 7;
  }
  // Écrit des blocs [titre?, texte] en choisissant la plus grande taille lisible, puis en continuant sur d'autres pages
  function corps(c, q, blocs) {
    var y0 = entete(c, q), bas = H - 14, larg = W - 2 * M, t = 22;
    var mesure = function (t) {
      return blocs.reduce(function (s, b) {
        c.police(false, t); var h = c.haut(t) * c.lignes(b[1], larg).length;
        return s + h + (b[0] ? c.haut(Math.max(12, t * .72)) + 1 : 0) + 4;
      }, 0);
    };
    while (t > 14 && y0 + mesure(t) > bas) t -= 2;
    var y = y0, tt = Math.max(12, t * .72);
    blocs.forEach(function (b, bi) {
      c.police(false, t); var lg = c.lignes(b[1], larg), titre = b[0];
      while (lg.length || titre) {
        var reste = bas - y - (titre ? c.haut(tt) + 1 : 0), nb = Math.floor(reste / c.haut(t));
        if (nb < Math.min(2, lg.length)) { y = entete(c, q, true); if (bi && !titre) titre = b[0] ? b[0] + " (suite)" : ""; continue; }
        if (titre) { c.police(true, tt, ACCENT); y = c.ecrire(c.lignes(titre, larg).slice(0, 1), M, y, tt) + 1; titre = ""; }
        c.police(false, t); y = c.ecrire(lg.splice(0, nb), M, y, t);
        if (lg.length) y = entete(c, q, true);
      }
      y += 4;
    });
  }
  // Réponse d'une question, texte simple ou tableau
  function reponse(q, val) {
    if (q.cartes) {
      var pose = q.cases.map(function () { return []; });
      q.cartes.forEach(function (c, i) { var x = /^(\d+)(!?)$/.exec(val(q.k + (i + 1)) || ""); if (x && pose[x[1] - 1]) pose[x[1] - 1].push(c[0] + (x[2] ? " (hésitation)" : "")); });
      var lg = q.cases.map(function (c, i) { return pose[i].length ? c + " : " + pose[i].join(" ; ") : ""; }).filter(Boolean);
      return lg.length ? [["", lg.join("\n")]] : [];
    }
    if (!q.cols) { var v = (val(q.k) || "").trim(); return v ? [["", v]] : []; }
    var out = [];
    if (q.sens === "col") q.cols.forEach(function (col, ci) {
      var l = q.rows.map(function (r, ri) { var v = (val(q.k + ":" + (ri + 1) + ":" + (ci + 1)) || "").trim(); return v ? r + " : " + v.replace(/\n+/g, " ; ") : ""; }).filter(Boolean);
      if (l.length) out.push([col, l.join("\n")]);
    });
    else q.rows.forEach(function (r, ri) {
      var l = q.cols.map(function (col, ci) { var v = (val(q.k + ":" + (ri + 1) + ":" + (ci + 1)) || "").trim(); return v ? (q.cols.length > 1 ? col + " : " : "") + v.replace(/\n+/g, " ; ") : ""; }).filter(Boolean);
      if (l.length) out.push([r, l.join(" · ")]);
    });
    return out;
  }
  function date(iso) { var x = iso ? new Date(iso) : new Date(); return x.toLocaleDateString("fr-FR", { day: "numeric", month: "long", year: "numeric" }); }

  /* PDF d'une équipe : questions et réponses */
  function equipe(a, eq, val, quand) {
    return charger().then(function (f) {
      var c = creer(f, "Atelier " + a.n + " · " + noms(eq) + " · " + eq.etab), vides = [];
      couverture(c, a, noms(eq), [eq.etab, date(quand)]);
      a.travaux.forEach(function (q) {
        var r = reponse(q, val);
        if (!r.length) { vides.push("Étape " + q.e + " · " + q.q); return; }
        // un tableau annuel tient mieux avec une page par colonne
        if (q.cols && q.sens === "col") r.forEach(function (b) { corps(c, Object.assign({}, q, { q: q.q + " · " + b[0] }), [["", b[1]]]); });
        else corps(c, q, r);
      });
      if (vides.length) corps(c, { e: a.temps.length, et: "Pour la discussion", q: "Questions restées ouvertes" }, [["", vides.map(function (v) { return "– " + v; }).join("\n")]]);
      c.pieds(); return c.d;
    });
  }
  /* PDF d'un atelier : pour chaque question, les réponses de toutes les équipes */
  function atelier(a, equipes, session) {
    return charger().then(function (f) {
      var c = creer(f, "Atelier " + a.n + " · " + a.titre + (session ? " · " + session : ""));
      couverture(c, a, "Les réponses des équipes", [session, equipes.length + (equipes.length > 1 ? " équipes" : " équipe"), date()]);
      a.travaux.forEach(function (q) {
        var blocs = [];
        equipes.forEach(function (e) { var r = reponse(q, e.val); if (r.length) blocs.push([e.nom, r.map(function (b) { return (b[0] ? b[0] + " — " : "") + b[1]; }).join("\n")]); });
        if (blocs.length) corps(c, q, blocs);
      });
      c.pieds(); return c.d;
    });
  }
  window.CPE_PDF = { equipe: equipe, atelier: atelier, reponse: reponse, noms: noms };
})();
