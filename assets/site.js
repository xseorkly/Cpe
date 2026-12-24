/* Entrer dans le métier de CPE — comportements du site.
   Les notes sont enregistrées dans le navigateur (localStorage, préfixe cpe3:).
   Seul le travail d'équipe est envoyé au formateur : voir equipe.js. */
(function () {
  "use strict";
  var P = "cpe3:";
  var D = window.CPE_DATA || { ateliers: [], mallette: [], approfondir: {}, echelle: [] };

  function get(k) { try { return localStorage.getItem(P + k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(P + k, v); return true; } catch (e) { return false; } }
  function del(k) { try { localStorage.removeItem(P + k); } catch (e) {} }
  function allKeys() {
    var out = [];
    try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (k && k.indexOf(P) === 0) out.push(k.slice(P.length)); } } catch (e) {}
    return out.sort();
  }
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  function confirmTwice(btn, msg, action) {
    if (btn.dataset.armed === "1") { action(); return; }
    var orig = btn.textContent; btn.dataset.armed = "1"; btn.textContent = msg;
    setTimeout(function () { btn.dataset.armed = ""; btn.textContent = orig; }, 4000);
  }

  /* ---------- Notes (ateliers, mallette, approfondir) ---------- */
  $$("textarea[data-note]").forEach(function (t) {
    var key = "note:" + t.dataset.note;
    var v = get(key); if (v !== null) t.value = v;
    if (t.dataset.label) set("label:" + t.dataset.note, t.dataset.label);
    var timer, badge = document.createElement("span"); badge.className = "saved"; badge.setAttribute("aria-live", "polite");
    var lab = t.id ? $('label[for="' + t.id + '"]') : null; if (lab) lab.appendChild(badge);
    t.addEventListener("input", function () {
      var ok = t.value.trim() ? set(key, t.value) : (del(key), true);
      clearTimeout(timer); badge.textContent = ok ? "Enregistré sur cet appareil" : "Enregistrement impossible : exportez vos notes";
      timer = setTimeout(function () { badge.textContent = ""; }, 1800);
    });
  });

  /* ---------- Ateliers : révélation progressive ---------- */
  var at = $("[data-atelier]");
  if (at) {
    var n = at.dataset.atelier, steps = parseInt(at.dataset.steps, 10), pk = "prog:a" + n;
    var sections = $$(".temps[data-temps]", at);
    var level = function () { var v = get(pk); return v === "fin" ? steps + 1 : Math.max(1, Math.min(steps, parseInt(v || "1", 10) || 1)); };
    var apply = function (scrollTo) {
      var lv = level();
      sections.forEach(function (s) {
        var idx = s.dataset.temps === "fin" ? steps + 1 : parseInt(s.dataset.temps, 10);
        s.hidden = idx > lv;
        s.classList.toggle("is-done", idx < lv);
      });
      $$(".stepper a", at).forEach(function (a) {
        var st = a.dataset.step === "fin" ? steps + 1 : parseInt(a.dataset.step, 10);
        a.classList.toggle("open", st <= lv); a.classList.toggle("current", st === lv); a.classList.toggle("done", st < lv);
        if (st === lv) a.setAttribute("aria-current", "step"); else a.removeAttribute("aria-current");
      });
      if (scrollTo) { var target = sections.filter(function (s) { return !s.hidden; }).pop(); if (target) { target.scrollIntoView({ block: "start" }); var h = $("h2", target); if (h) { h.setAttribute("tabindex", "-1"); h.focus({ preventScroll: true }); } } }
    };
    $$("[data-next]", at).forEach(function (b) {
      b.addEventListener("click", function () { set(pk, b.dataset.next); $$("[data-recall]").forEach(function (r) { var v = get("note:" + r.dataset.recall); if (v) r.textContent = v; }); apply(true); });
    });
    var reset = $("[data-reset]"); if (reset) reset.addEventListener("click", function () {
      confirmTwice(reset, "Confirmer : revenir à l'étape 1 (notes conservées)", function () {
        del(pk); del("seq:a" + n); history.replaceState(null, "", location.pathname); location.reload();
      });
    });
    // Séquence d'événements (atelier 8)
    $$("[data-sequence]", at).forEach(function (sq) {
      var evs = $$("[data-event]", sq), btn = $("[data-next-event]", sq), done = $("[data-seq-done]", sq), sk = "seq:a" + n;
      var show = function () {
        var c = Math.min(evs.length, parseInt(get(sk) || "0", 10) || 0);
        evs.forEach(function (e, i) { e.hidden = i >= c; });
        btn.hidden = c >= evs.length; done.hidden = c < evs.length;
      };
      btn.addEventListener("click", function () { set(sk, String((parseInt(get(sk) || "0", 10) || 0) + 1)); show(); });
      // Le formateur peut révéler lui-même les événements depuis l'administration
      document.addEventListener("cpe:seq", function (e) { if (e.detail === null) { btn.disabled = false; btn.textContent = "Révéler l'événement suivant"; return; } set(sk, String(e.detail)); show(); btn.disabled = true; btn.textContent = "Le formateur enverra l'événement suivant"; });
      show();
    });
    apply(false);
    // Un lien vers un document déjà révélé ouvre la bonne section
    if (location.hash) { var t = document.getElementById(location.hash.slice(1)); if (t && t.closest(".temps[hidden]")) location.hash = ""; }
  }

  /* ---------- Impression ---------- */
  // Délégué : fonctionne aussi pour les documents affichés après déverrouillage
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-print-doc]");
    if (!b) return;
    var d = b.closest(".doc"); $$(".print-target").forEach(function (x) { x.classList.remove("print-target"); });
    d.classList.add("print-target"); document.body.classList.add("print-one"); window.print();
  });
  // Lexique : une infobulle s'ouvre au toucher (les écrans tactiles n'ont pas de survol)
  document.addEventListener("click", function (e) {
    var t = e.target.closest && e.target.closest("dfn.lex");
    $$("dfn.lex.open").forEach(function (x) { if (x !== t) x.classList.remove("open"); });
    if (t) t.classList.toggle("open");
  });
  $$("[data-print-revealed]").forEach(function (b) { b.addEventListener("click", function () { document.body.classList.add("print-revealed"); window.print(); }); });
  $$("[data-print-page]").forEach(function (b) { b.addEventListener("click", function () { window.print(); }); });
  window.addEventListener("afterprint", function () {
    document.body.classList.remove("print-one", "print-revealed");
    $$(".print-target").forEach(function (x) { x.classList.remove("print-target"); });
  });

  /* ---------- Bilan formateur (diaporama) ---------- */
  var dlg = $("dialog.bilan");
  if (dlg) {
    var slides = [], pos = 0, counter = $(".slidecount", dlg), box = $(".slides", dlg), form = $("[data-unlock]", dlg);
    var err = $(".lock-err", dlg), pwdIn = $("input[type=password]", dlg), raw = $(".bilan-data", dlg);
    var ctrls = ["[data-prev]", "[data-next-slide]", "[data-full]", "[data-lock]"].map(function (q) { return $(q, dlg); });
    var b64 = function (x) { return Uint8Array.from(atob(x), function (c) { return c.charCodeAt(0); }); };
    var norm = function (p) { return String(p || "").replace(/\s+/g, "").toUpperCase(); };
    var decrypt = function (pwd) {
      if (!window.crypto || !crypto.subtle) return Promise.reject(new Error("crypto"));
      var d = JSON.parse(raw.textContent), enc = new TextEncoder();
      return crypto.subtle.importKey("raw", enc.encode(pwd), "PBKDF2", false, ["deriveKey"]).then(function (k) {
        return crypto.subtle.deriveKey({ name: "PBKDF2", salt: b64(d.s), iterations: 200000, hash: "SHA-256" }, k, { name: "AES-GCM", length: 256 }, false, ["decrypt"]);
      }).then(function (key) {
        return crypto.subtle.decrypt({ name: "AES-GCM", iv: b64(d.iv) }, key, b64(d.ct));
      }).then(function (buf) { return new TextDecoder().decode(buf); });
    };
    var show = function (i) {
      if (!slides.length) return;
      pos = Math.max(0, Math.min(slides.length - 1, i));
      slides.forEach(function (s, k) { s.classList.toggle("active", k === pos); });
      counter.textContent = (pos + 1) + " / " + slides.length;
      ctrls[0].disabled = pos === 0; ctrls[1].disabled = pos === slides.length - 1;
      var bar = $(".bilan-progress span", dlg); if (bar) bar.style.width = ((pos + 1) / slides.length * 100) + "%";
      box.scrollTop = 0;
    };
    var opened = function (html) {
      box.innerHTML = html; slides = $$(".slide", box);
      form.hidden = true; box.hidden = false; ctrls.forEach(function (c) { c.hidden = false; }); show(0);
    };
    var locked = function () {
      box.innerHTML = ""; slides = []; box.hidden = true; form.hidden = false; err.hidden = true;
      ctrls.forEach(function (c) { c.hidden = true; }); counter.textContent = "";
      var bar = $(".bilan-progress span", dlg); if (bar) bar.style.width = "0";
      setTimeout(function () { pwdIn.focus(); }, 50);
    };
    var tryOpen = function (pwd, remember) {
      return decrypt(norm(pwd)).then(function (html) { if (remember) set("formateur", norm(pwd)); opened(html); return true; });
    };
    $$("[data-open-bilan]").forEach(function (b) {
      b.addEventListener("click", function () {
        dlg.showModal();
        if (slides.length) { show(0); return; }
        locked();
        var saved = get("formateur");
        if (saved) tryOpen(saved, false).catch(function () { del("formateur"); });
      });
    });
    form.addEventListener("submit", function (e) {
      e.preventDefault(); err.hidden = true;
      var btn = $("[data-unlock-btn]", dlg); if (btn) { btn.disabled = true; btn.textContent = "Ouverture…"; }
      var done = function () { if (btn) { btn.disabled = false; btn.textContent = "Déverrouiller"; } };
      tryOpen(pwdIn.value, true).then(function () { pwdIn.value = ""; done(); }).catch(function (x) {
        done();
        err.textContent = x && x.message === "crypto" ? "Votre navigateur ne permet pas d'ouvrir le bilan ici. Ouvrez le site en ligne (https)." : "Mot de passe incorrect.";
        err.hidden = false; pwdIn.select();
      });
    });
    ctrls[3].addEventListener("click", function () { del("formateur"); locked(); });
    ctrls[0].addEventListener("click", function () { show(pos - 1); });
    ctrls[1].addEventListener("click", function () { show(pos + 1); });
    $("[data-close]", dlg).addEventListener("click", function () { dlg.close(); });
    ctrls[2].addEventListener("click", function (e) {
      dlg.classList.toggle("full"); e.currentTarget.textContent = dlg.classList.contains("full") ? "Réduire" : "Plein écran";
    });
    dlg.addEventListener("close", function () { dlg.classList.remove("full"); ctrls[2].textContent = "Plein écran"; });
    document.addEventListener("keydown", function (e) {
      if (!dlg.open || !slides.length) return;
      if (e.key === "ArrowRight" || e.key === " " || e.key === "PageDown") { show(pos + 1); e.preventDefault(); }
      if (e.key === "ArrowLeft" || e.key === "PageUp") { show(pos - 1); e.preventDefault(); }
    });
  }


  /* ---------- Propositions de réponse (protégées) ---------- */
  $$("[data-pistes]").forEach(function (box) {
    var form = $("[data-pistes-form]", box), body = $(".pistes-body", box), raw = $(".pistes-data", box);
    var err = $(".lock-err", box), inp = $("input[type=password]", box), lockBtn = $("[data-pistes-lock]", box);
    var b64 = function (x) { return Uint8Array.from(atob(x), function (c) { return c.charCodeAt(0); }); };
    var norm = function (p) { return String(p || "").replace(/\s+/g, "").toUpperCase(); };
    var dec = function (pwd) {
      if (!window.crypto || !crypto.subtle) return Promise.reject(new Error("crypto"));
      var d = JSON.parse(raw.textContent), enc = new TextEncoder();
      return crypto.subtle.importKey("raw", enc.encode(pwd), "PBKDF2", false, ["deriveKey"]).then(function (k) {
        return crypto.subtle.deriveKey({ name: "PBKDF2", salt: b64(d.s), iterations: 200000, hash: "SHA-256" }, k, { name: "AES-GCM", length: 256 }, false, ["decrypt"]);
      }).then(function (key) { return crypto.subtle.decrypt({ name: "AES-GCM", iv: b64(d.iv) }, key, b64(d.ct)); })
        .then(function (buf) { return new TextDecoder().decode(buf); });
    };
    var show = function (html) { body.innerHTML = html; body.hidden = false; form.hidden = true; lockBtn.hidden = false; };
    var hide = function () { body.innerHTML = ""; body.hidden = true; form.hidden = false; lockBtn.hidden = true; err.hidden = true; };
    var saved = get("formateur"); if (saved) dec(saved).then(show).catch(function () {});
    form.addEventListener("submit", function (e) {
      e.preventDefault(); err.hidden = true;
      var btn = $("button[type=submit]", form), lab = btn.textContent; btn.disabled = true; btn.textContent = "Ouverture…";
      dec(norm(inp.value)).then(function (h) { set("formateur", norm(inp.value)); inp.value = ""; show(h); })
        .catch(function (x) { err.textContent = x && x.message === "crypto" ? "Votre navigateur ne permet pas d'ouvrir ce contenu ici. Ouvrez le site en ligne (https)." : "Mot de passe incorrect."; err.hidden = false; })
        .then(function () { btn.disabled = false; btn.textContent = lab; });
    });
    lockBtn.addEventListener("click", function () { del("formateur"); hide(); });
    var dlgP = box.closest("dialog");
    if (dlgP) {
      $$("[data-open-pistes]").forEach(function (b) {
        b.addEventListener("click", function () {
          dlgP.showModal();
          var sv = get("formateur");
          if (body.hidden && sv) dec(sv).then(show).catch(function () {});
          if (body.hidden) setTimeout(function () { inp.focus(); }, 50);
        });
      });
      $("[data-pistes-close]", box).addEventListener("click", function () { dlgP.close(); });
    }
  });


  /* ---------- Votes (baromètres, votes à chaud) ---------- */
  $$("input[data-vote]").forEach(function (r) {
    var k = "vote:" + r.dataset.vote;
    if (get(k) === r.value) r.checked = true;
    r.addEventListener("change", function () { set(k, r.value); set("label:" + k, r.dataset.voteQ || ""); refreshVotes(); });
  });
  function refreshVotes() {
    $$("[data-recall-vote]").forEach(function (b) { var v = get("vote:" + b.dataset.recallVote); if (v) b.textContent = v; });
  }
  refreshVotes();


  /* ---------- Dossier imprimable (PDF intégré) ---------- */
  $$("[data-kit]").forEach(function (k) {
    var fr = $("iframe", k), src = k.dataset.src;
    var load = function (page) { fr.src = src + "#page=" + (page || 1) + "&view=FitH"; };
    k.addEventListener("toggle", function () { if (k.open && !fr.getAttribute("src")) load(1); });
    $$("[data-kit-page]", k).forEach(function (a) {
      a.addEventListener("click", function (e) {
        if (window.innerWidth < 700) return;
        e.preventDefault(); load(a.dataset.kitPage);
        $$("[data-kit-page]", k).forEach(function (x) { x.classList.toggle("is-on", x === a); });
      });
    });
  });


  /* ---------- Quiz flash ---------- */
  $$("[data-qz]").forEach(function (q) {
    var b = $("[data-qz-show]", q), a = $(".qz-a", q);
    b.addEventListener("click", function () { a.hidden = !a.hidden; b.textContent = a.hidden ? "Afficher la réponse" : "Masquer la réponse"; });
  });
  $$("[data-qz-all]").forEach(function (b) { b.addEventListener("click", function () { $$(".qz-a").forEach(function (a) { a.hidden = false; }); }); });

  /* ---------- Dossier documentaire : filtres, recherche, liens ---------- */
  $$("[data-dossier]").forEach(function (dz) {
    var docs = $$(".doc-lib", dz), filters = $$("[data-filter]", dz), q = $("[data-doc-search]", dz), none = $("[data-no-result]", dz), cur = "";
    var run = function () {
      var term = (q && q.value || "").trim().toLowerCase(), shown = 0;
      docs.forEach(function (d) {
        var okG = !cur || (" " + d.dataset.groups + " ").indexOf(" " + cur + " ") > -1;
        var okT = !term || d.textContent.toLowerCase().indexOf(term) > -1;
        d.hidden = !(okG && okT); d.classList.toggle("is-hit", !!term && okT);
        if (!d.hidden) shown++;
      });
      if (none) none.hidden = shown > 0;
    };
    filters.forEach(function (f) { f.addEventListener("click", function () { cur = f.dataset.filter; filters.forEach(function (x) { x.classList.toggle("is-on", x === f); }); run(); }); });
    if (q) q.addEventListener("input", run);
  });
  $$("a[data-open-doc], .chip-link").forEach(function (l) {
    l.addEventListener("click", function () {
      var t = document.getElementById(l.getAttribute("href").slice(1)); if (!t) return;
      if (t.hidden) { t.hidden = false; }
      if (t.tagName === "DETAILS") t.open = true;
    });
  });

  /* ---------- Rappel de la première réaction ---------- */
  $$("[data-recall]").forEach(function (b) {
    var v = get("note:" + b.dataset.recall); if (v) b.textContent = v;
  });

  /* ---------- Critères de réussite ---------- */
  $$("input[data-check]").forEach(function (c) {
    c.checked = get("check:" + c.dataset.check) === "1";
    c.addEventListener("change", function () { if (c.checked) set("check:" + c.dataset.check, "1"); else del("check:" + c.dataset.check); });
  });

  /* ---------- Accueil : état d'avancement ---------- */
  $$("[data-state-for]").forEach(function (el) {
    var k = el.dataset.stateFor, p = get("prog:a" + k);
    if (p === "fin") el.textContent = "✓ Terminé";
    else if (p && p !== "1") el.textContent = "En cours · étape " + p;
  });

  /* ---------- Positionnement ---------- */
  var radios = $$("input[data-pos]");
  if (radios.length) {
    var refresh = function () {
      D.ateliers.forEach(function (a) {
        var d = parseInt(get("pos:debut:" + a.n) || "0", 10), f = parseInt(get("pos:fin:" + a.n) || "0", 10);
        var cell = $('[data-delta="' + a.n + '"]'); if (!cell) return;
        cell.textContent = d && f ? (f - d > 0 ? "+" : "") + (f - d) : "";
        cell.classList.toggle("up", d && f && f > d);
      });
    };
    radios.forEach(function (r) {
      if (get("pos:" + r.dataset.pos) === r.value) r.checked = true;
      r.addEventListener("change", function () { set("pos:" + r.dataset.pos, r.value); refresh(); });
    });
    refresh();
  }

  /* ---------- Carnet : rendu, export, import ---------- */
  function noteBlocks() {
    var groups = [];
    D.ateliers.forEach(function (a) {
      var items = [];
      a.temps.forEach(function (t, i) { var v = get("note:a" + a.n + ":t" + (i + 1)); if (v) items.push(["Étape " + (i + 1) + " · " + t, v]); });
      (a.travaux || []).forEach(function (q) {
        var pre = "Équipe · étape " + q.e + " · " + q.q;
        if (q.cartes) {
          var pl = q.cases.map(function (c, ci) { var x = q.cartes.filter(function (_, i) { return parseInt(get("note:" + q.k + (i + 1)) || "0", 10) === ci + 1; }).map(function (z) { return z[0]; }); return x.length ? c + " : " + x.join(" ; ") : ""; }).filter(Boolean);
          if (pl.length) items.push([pre, pl.join("\n")]); return;
        }
        if (!q.cols) { var t = get("note:" + q.k); if (t) items.push([pre, t]); return; }
        q.cols.forEach(function (c, ci) { var l = q.rows.map(function (r, ri) { var x = get("note:" + q.k + ":" + (ri + 1) + ":" + (ci + 1)); return x ? r + " : " + x : ""; }).filter(Boolean); if (l.length) items.push([pre + " · " + c, l.join("\n")]); });
      });
      allKeys().forEach(function (k) { if (k.indexOf("vote:a" + a.n + ":") === 0) items.push(["Vote · " + (get("label:" + k) || ""), get(k)]); });
      var b = get("note:a" + a.n + ":fin"); if (b) items.push(["Bilan personnel", b]);
      groups.push(["Atelier " + a.n + " · " + a.titre, items]);
    });
    var m = [];
    D.mallette.forEach(function (t, i) {
      [["methode", "Ma méthode"], ["contacts", "Mes interlocuteurs"], ["verifier", "À vérifier"]].forEach(function (f) {
        var v = get("note:mallette:" + (i + 1) + ":" + f[0]); if (v) m.push(["Fiche " + (i + 1) + " · " + t + " · " + f[1], v]);
      });
    });
    var plan = get("note:mallette:plan"); if (plan) m.push(["Plan des trente premiers jours", plan]);
    groups.push(["Ma mallette", m]);
    var ap = [];
    allKeys().forEach(function (k) { if (k.indexOf("note:appr:") === 0) ap.push([get("label:" + k.slice(5)) || k.slice(10), get(k)]); });
    groups.push(["Approfondissements", ap]);
    var pos = [];
    D.ateliers.forEach(function (a) {
      var d = get("pos:debut:" + a.n), f = get("pos:fin:" + a.n);
      if (d || f) pos.push(["Atelier " + a.n + " · " + a.but, "Début : " + (d ? d + " (" + D.echelle[d - 1] + ")" : "—") + " · Fin : " + (f ? f + " (" + D.echelle[f - 1] + ")" : "—")]);
    });
    groups.push(["Mon positionnement", pos]);
    return groups;
  }
  var list = $("#carnet-list");
  if (list) {
    var html = "", any = false;
    noteBlocks().forEach(function (g) {
      html += '<section class="carnet-at"><h2>' + esc(g[0]) + "</h2>";
      if (!g[1].length) html += '<p class="muted small">Rien de noté pour l\'instant.</p>';
      g[1].forEach(function (it) { any = true; html += '<div class="carnet-entry"><h4>' + esc(it[0]) + "</h4><p>" + esc(it[1]) + "</p></div>"; });
      html += "</section>";
    });
    list.innerHTML = (any ? "" : '<p class="muted">Votre carnet est vide. Vos notes apparaîtront ici dès que vous écrirez dans un atelier.</p>') + html;
  }
  function download(name, text, type) {
    var a = document.createElement("a"), u = URL.createObjectURL(new Blob([text], { type: type }));
    a.href = u; a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(u); }, 1000);
  }
  $$("[data-export]").forEach(function (b) {
    b.addEventListener("click", function () {
      var date = new Date().toISOString().slice(0, 10);
      if (b.dataset.export === "json") {
        var o = { format: "cpe3", exporte: date, donnees: {} };
        allKeys().forEach(function (k) { if (k !== "formateur") o.donnees[k] = get(k); });
        download("carnet-cpe-" + date + ".json", JSON.stringify(o, null, 2), "application/json");
        return;
      }
      if (b.dataset.export === "doc") {
        var h = "<h1>Mon carnet de formation CPE</h1><p>Exporté le " + date + "</p>";
        noteBlocks().forEach(function (g) { if (g[1].length) h += "<h2>" + esc(g[0]) + "</h2>" + g[1].map(function (it) { return "<h3>" + esc(it[0]) + "</h3><p>" + esc(it[1]).replace(/\n/g, "<br>") + "</p>"; }).join(""); });
        download("carnet-cpe-" + date + ".doc", "\ufeff<html><head><meta charset='utf-8'><style>body{font-family:Calibri,Arial;font-size:11pt}h2{color:#b4532a}</style></head><body>" + h + "</body></html>", "application/msword");
        return;
      }
      var lines = ["# Mon carnet de formation CPE", "", "Exporté le " + date + ". Notes personnelles, fictives, sans donnée identifiante.", ""];
      noteBlocks().forEach(function (g) {
        if (!g[1].length) return;
        lines.push("## " + g[0], "");
        g[1].forEach(function (it) { lines.push("### " + it[0], "", it[1], ""); });
      });
      download("carnet-cpe-" + date + ".md", lines.join("\n"), "text/markdown;charset=utf-8");
    });
  });
  var imp = $("[data-import]");
  if (imp) imp.addEventListener("change", function () {
    var f = imp.files[0]; if (!f) return;
    var r = new FileReader();
    r.onload = function () {
      try {
        var o = JSON.parse(r.result); if (o.format !== "cpe3" || !o.donnees) throw new Error();
        Object.keys(o.donnees).forEach(function (k) { set(k, o.donnees[k]); });
        location.reload();
      } catch (e) { var msg = document.createElement("p"); msg.className = "small"; msg.style.color = "var(--danger)"; msg.textContent = "Ce fichier n'est pas une sauvegarde du carnet."; imp.closest(".actions").after(msg); }
    };
    r.readAsText(f);
  });
  var wipe = $("[data-wipe]");
  if (wipe) wipe.addEventListener("click", function () {
    confirmTwice(wipe, "Confirmer l'effacement définitif", function () { allKeys().forEach(del); location.reload(); });
  });

  /* ---------- Accès formateur : le mot de passe se saisit une fois par ordinateur ---------- */
  var norme = function (p) { return String(p || "").replace(/\s+/g, "").toUpperCase(); };
  function verifier(pwd) {
    if (!window.crypto || !crypto.subtle) return Promise.reject(new Error("crypto"));
    var b = function (x) { return Uint8Array.from(atob(x), function (c) { return c.charCodeAt(0); }); }, d = D.acces;
    return crypto.subtle.importKey("raw", new TextEncoder().encode(pwd), "PBKDF2", false, ["deriveKey"])
      .then(function (k) { return crypto.subtle.deriveKey({ name: "PBKDF2", salt: b(d.s), iterations: 200000, hash: "SHA-256" }, k, { name: "AES-GCM", length: 256 }, false, ["decrypt"]); })
      .then(function (k) { return crypto.subtle.decrypt({ name: "AES-GCM", iv: b(d.iv) }, k, b(d.ct)); });
  }
  $$("[data-acces]").forEach(function (l) {
    if (get("formateur")) l.textContent = "Espace formateur";
    l.addEventListener("click", function (e) {
      if (get("formateur")) return;   // déjà identifié sur cet ordinateur
      e.preventDefault();
      var m = document.createElement("dialog"); m.className = "acces"; m.setAttribute("aria-label", "Accès formateur");
      m.innerHTML = '<form><h2>Accès formateur</h2><label for="acces-mdp">Mot de passe de la formation</label><input id="acces-mdp" type="password" autocomplete="current-password" required><p class="lock-err" role="alert" hidden></p><p class="small muted">À saisir une seule fois : cet ordinateur s\'en souviendra. Sur un ordinateur partagé, cliquez sur « Se déconnecter » en partant.</p><div class="actions"><button class="btn" type="submit">Entrer</button><button class="btn ghost" type="button" data-non>Annuler</button></div></form>';
      document.body.appendChild(m); m.showModal();
      $("[data-non]", m).addEventListener("click", function () { m.close(); });
      m.addEventListener("close", function () { m.remove(); });
      $("form", m).addEventListener("submit", function (ev) {
        ev.preventDefault(); var p = norme($("input", m).value), err = $(".lock-err", m), b = $("[type=submit]", m); err.hidden = true; b.disabled = true;
        verifier(p).then(function () { set("formateur", p); location.href = l.dataset.acces; })
          .catch(function (x) { b.disabled = false; err.hidden = false; err.textContent = x && x.message === "crypto" ? "Ouvrez le site en ligne (https) pour vous identifier." : "Mot de passe incorrect."; $("input", m).select(); });
      });
    });
  });
  $$("[data-acces-fin]").forEach(function (b) {
    var admin = false; try { admin = !!localStorage.getItem("cpe3-admin"); } catch (e) {}
    b.hidden = !(get("formateur") || admin);
    b.addEventListener("click", function () { del("formateur"); try { localStorage.removeItem("cpe3-admin"); sessionStorage.removeItem("cpe3-admin"); } catch (e) {} location.href = b.dataset.accesFin; });
  });
})();
