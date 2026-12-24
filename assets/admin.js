/* Entrer dans le métier de CPE — administration : travaux des équipes. */
(function () {
  "use strict";
  var zone = document.getElementById("admin"); if (!zone) return;
  var D = window.CPE_DATA, URL_ = ((window.CPE_CONFIG || {}).script || "").trim(), ACTIF = /^https?:\/\//.test(URL_);
  var S = "cpe3-admin", mdp = null, L = null, at = 1, session = null, occupe = false, garde = false;
  var essai = false;   // mot de passe de la formation tenté une fois, sans message en cas de refus
  try { mdp = localStorage.getItem(S) || sessionStorage.getItem(S); if (!mdp && (mdp = localStorage.getItem("cpe3:formateur"))) essai = true; } catch (e) {}
  var $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var STATUT = { "": "En cours", "a-lire": "À lire", lu: "Lu", "a-reprendre": "À reprendre", valide: "Validé" };
  var quand = function (iso) { return iso ? new Date(iso).toLocaleString("fr-FR", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" }) : ""; };

  function api(action, d) {
    return fetch(URL_, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(Object.assign({ action: "admin." + action, mdp: mdp }, d)) })
      .then(function (r) { return r.json(); }).then(function (r) { if (!r.ok) { var x = new Error(r.erreur); x.code = r.code; x.connu = true; throw x; } return r; });
  }
  var lisible = function (e) { return e && e.connu ? e.message : "Connexion au script Google impossible. Vérifiez votre connexion, puis réessayez."; };

  function connexion(msg) {
    if (!ACTIF) {
      zone.innerHTML = '<section class="block"><h2>L\'espace est prêt, il reste à le relier à votre Google Drive</h2><p>Tant que le script Google n\'est pas installé, les équipes téléchargent leur PDF mais rien n\'arrive ici.</p><ol><li>Installez le script fourni en suivant <a href="https://github.com/xseorkly/Cpe/blob/main/_build/script_google/INSTALLATION.md" target="_blank" rel="noopener">le mode d\'emploi pas à pas</a> (environ 10 minutes).</li><li>Collez son adresse dans le fichier <code>assets/config.js</code>.</li><li>Rechargez cette page.</li></ol></section>';
      return;
    }
    zone.innerHTML = '<section class="block admin-login"><h2>Se connecter</h2><form><label for="adm">Mot de passe d\'administration</label><div class="lock-row"><input id="adm" type="password" autocomplete="current-password" required><button class="btn" type="submit">Ouvrir</button></div><p class="lock-err" role="alert"' + (msg ? "" : " hidden") + ">" + esc(msg) + '</p><label class="adm-garde"><input type="checkbox" data-garde checked> Se souvenir de moi sur cet ordinateur</label><p class="small muted">C\'est celui que vous avez choisi dans le script Google.</p></form></section>';
    $("form", zone).addEventListener("submit", function (e) { e.preventDefault(); mdp = $("#adm").value; garde = $("[data-garde]").checked; essai = false; $("button", zone).disabled = true; charger(true); });
  }
  function charger(premier) {
    if (occupe) return; occupe = true;
    return api("liste").then(function (r) {
      essai = false; try { sessionStorage.setItem(S, mdp); if (garde) localStorage.setItem(S, mdp); } catch (e) {}
      var fin = $("[data-acces-fin]"); if (fin) fin.hidden = false;
      L = r; if (session === null) session = r.config.session;
      rendu();
    }).catch(function (e) {
      if (e.code === "mdp") { var muet = essai; essai = false; mdp = null; try { sessionStorage.removeItem(S); localStorage.removeItem(S); } catch (x) {} L = null; connexion(muet ? "" : e.message); }
      else if (premier || !L) connexion(lisible(e)); else info(lisible(e), true);
    }).finally(function () { occupe = false; });
  }
  function info(t, err) { var i = $("[data-info]"); if (i) { i.textContent = t; i.classList.toggle("err", !!err); } }
  function agir(action, d, ok) { info("Enregistrement…"); return api(action, d).then(function (r) { info(ok || "Enregistré."); return r; }).catch(function (e) { info(lisible(e), true); throw e; }); }

  /* ---------- Données ---------- */
  var A = function () { return D.ateliers[at - 1]; };
  function equipes() { return L.equipes.filter(function (e) { return e.session === session; }); }
  function travail(code, n) { return L.travaux.filter(function (t) { return t.code === code && t.atelier === (n || at); })[0]; }
  function val(t) { return function (k) { return t && t.champs[k] ? t.champs[k].v : ""; }; }
  function nomEq(e) { return window.CPE_PDF.noms(e) + " — " + e.etab; }
  function avecReponses() { return equipes().map(function (e, i) { var t = travail(e.code); return { e: e, t: t, val: val(t), nom: nomEq(e), num: i + 1 }; }).filter(function (x) { return x.t && Object.keys(x.t.champs).some(function (k) { return x.t.champs[k].v; }); }); }
  function avancement(t) {
    var T = A().travaux; return [T.filter(function (q) { return window.CPE_PDF.reponse(q, val(t)).length; }).length, T.length];
  }

  /* ---------- Écran principal ---------- */
  function rendu() {
    var foc = document.activeElement; if (foc && zone.contains(foc) && /TEXTAREA|INPUT|SELECT/.test(foc.tagName) && $(".adm-top")) return;   // ne rien effacer pendant la saisie
    if ($$("details[data-code] textarea", zone).some(function (t) { return t.value !== t.defaultValue; })) return;
    var ouverts = $$("details[data-code][open]", zone).map(function (d) { return d.dataset.code; }), a = A(), eqs = equipes(), c = L.config, p = c.pilote[String(at)] || {};
    var sessions = [c.session]; L.equipes.forEach(function (e) { if (sessions.indexOf(e.session) < 0) sessions.push(e.session); }); if (sessions.indexOf(session) < 0) session = c.session;
    var alire = function (n) { return L.travaux.filter(function (t) { return t.session === session && t.atelier === n && t.etat === "rendu" && t.statut === "a-lire"; }).length; };
    var h = '<div class="adm-top"><label>Session affichée <select data-session>' + sessions.map(function (s) { return "<option" + (s === session ? " selected" : "") + ">" + esc(s) + "</option>"; }).join("") + '</select></label><span class="small" data-info role="status"></span><span class="adm-btns"><a class="btn ghost small" href="' + esc(L.dossier) + '" target="_blank" rel="noopener">Dossier Google Drive</a><button class="btn ghost small" type="button" data-maj>Actualiser</button><button class="btn ghost small" type="button" data-sortir>Se déconnecter</button></span></div>';
    h += '<nav class="adm-ateliers" aria-label="Ateliers">' + D.ateliers.map(function (x) { var k = alire(x.n); return '<button type="button" data-at="' + x.n + '"' + (x.n === at ? ' aria-current="true"' : "") + "><strong>" + x.n + "</strong><span>" + esc(x.titre) + "</span>" + (k ? '<em title="à lire">' + k + "</em>" : "") + "</button>"; }).join("") + "</nav>";
    var rep = avecReponses();
    h += '<section class="block"><div class="adm-titre"><div><p class="label">Atelier ' + at + "</p><h2>" + esc(a.titre) + '</h2></div><div class="actions"><button class="btn" type="button" data-projeter' + (rep.length ? "" : " disabled") + '>Projeter les réponses</button><button class="btn ghost" type="button" data-pdf-tous' + (rep.length ? "" : " disabled") + ">PDF de toutes les équipes</button></div></div>";
    if (!eqs.length) h += '<p class="muted">Aucune équipe inscrite dans cette session. Elles apparaîtront ici dès qu\'elles auront saisi leurs noms sur la page d\'un atelier.</p>';
    h += '<div class="adm-equipes">' + eqs.map(function (e) {
      var t = travail(e.code), av = avancement(t), rendu_ = t && t.etat === "rendu", st = rendu_ ? t.statut : "";
      var corps = a.travaux.map(function (q) { var r = window.CPE_PDF.reponse(q, val(t)); return r.length ? '<div class="adm-rep"><h4><span>Étape ' + q.e + "</span> " + esc(q.q) + "</h4>" + r.map(function (b) { return "<p>" + (b[0] ? "<strong>" + esc(b[0]) + "</strong><br>" : "") + esc(b[1]).replace(/\n/g, "<br>") + "</p>"; }).join("") + "</div>" : ""; }).join("");
      return '<details class="adm-eq" data-code="' + e.code + '"' + (ouverts.indexOf(e.code) > -1 ? " open" : "") + '><summary><span class="adm-nom"><strong>' + esc(window.CPE_PDF.noms(e)) + '</strong><span class="small muted">' + esc(e.etab) + " · code " + e.code + '</span></span><span class="adm-av"><span class="barre"><i style="width:' + (av[1] ? av[0] / av[1] * 100 : 0) + '%"></i></span><span class="small">' + av[0] + " / " + av[1] + '</span></span><span class="puce p-' + st + '">' + (rendu_ ? STATUT[st] : t ? "En cours" : "Pas commencé") + '</span></summary><div class="adm-corps">' +
        (rendu_ ? '<p class="small muted">Envoyé le ' + quand(t.rendu) + (t.envois > 1 ? " · version " + t.envois : "") + "</p>" : "") + (corps || '<p class="muted">Pas encore de réponse.</p>') +
        (t && corps ? '<div class="actions"><button class="btn small" type="button" data-pdf-eq="' + e.code + '">Ouvrir le PDF</button>' + (t.pdfUrl ? '<a class="btn ghost small" href="' + esc(t.pdfUrl) + '" target="_blank" rel="noopener">PDF reçu dans Drive</a>' : "") + "</div>" : "") +
        (rendu_ ? '<div class="adm-retour"><label for="ret-' + e.code + '">Votre retour à l\'équipe</label><textarea id="ret-' + e.code + '" rows="3" maxlength="3000">' + esc(t.retour) + '</textarea><div class="actions"><button class="btn small ghost" type="button" data-ret="lu">Marquer comme lu</button><button class="btn small ghost" type="button" data-ret="a-reprendre">À reprendre</button><button class="btn small" type="button" data-ret="valide">Valider</button></div></div>' : "") + "</div></details>";
    }).join("") + "</div></section>";
    // votes
    var V = L.votes.filter(function (v) { return v.session === session && v.atelier === at; }), par = {};
    V.forEach(function (v) { var k = v.vote; par[k] = par[k] || { q: v.question, o: {}, n: 0 }; par[k].o[v.option] = (par[k].o[v.option] || 0) + 1; par[k].n++; });
    if (V.length) h += '<section class="block"><h2>Votes</h2><div class="adm-votes">' + Object.keys(par).sort().map(function (k) { var x = par[k]; return "<div><h4>" + esc(x.q) + '</h4><p class="small muted">' + x.n + (x.n > 1 ? " votes" : " vote") + "</p>" + Object.keys(x.o).sort().map(function (o) { return '<div class="vote-l"><span>' + esc(o) + '</span><span class="barre"><i style="width:' + x.o[o] / x.n * 100 + '%"></i></span><b>' + x.o[o] + "</b></div>"; }).join("") + "</div>"; }).join("") + "</div></section>";
    // pilotage
    h += '<section class="block"><h2>Piloter l\'atelier ' + at + '</h2><p class="muted">Les écrans des équipes suivent vos choix en une vingtaine de secondes.</p><label>Étapes ouvertes <select data-etape><option value="0">Libre : chacun avance à son rythme</option>' + a.temps.map(function (t, i) { return '<option value="' + (i + 1) + '"' + (p.etape === i + 1 ? " selected" : "") + ">Jusqu'à l'étape " + (i + 1) + " · " + esc(t) + "</option>"; }).join("") + "</select></label>";
    if (a.seq.length) { var s = p.seq == null ? null : p.seq; h += '<div class="adm-seq"><p><strong>Événements de la matinée :</strong> ' + (s === null ? "chaque équipe les révèle elle-même." : s + " sur " + a.seq.length + " envoyés.") + "</p>" + (s ? '<p class="small"><strong>' + a.seq[s - 1][0] + "</strong> · " + esc(a.seq[s - 1][1]) + "</p>" : "") + '<div class="actions">' + (s === null ? '<button class="btn small" type="button" data-seq="0">Prendre la main</button>' : '<button class="btn small" type="button" data-seq="' + (s + 1) + '"' + (s >= a.seq.length ? " disabled" : "") + '>Envoyer l\'événement suivant</button><button class="btn small ghost" type="button" data-seq="x">Rendre la main aux équipes</button>') + "</div></div>"; }
    h += "</section>";
    // réglages
    h += '<section class="block"><h2>Session</h2><form class="adm-session" data-form-session><label>Nom de la session en cours <input value="' + esc(c.session) + '" maxlength="60"></label><button class="btn small" type="submit">Enregistrer</button></form><p class="small muted">Un nouveau nom ouvre une nouvelle session : les équipes qui s\'inscriront ensuite y seront rangées.</p>' +
      '<p><label class="adm-ouv"><input type="checkbox" data-ouvert' + (c.ouvert ? " checked" : "") + "> Accepter les inscriptions et les envois</label></p>" +
      '<details class="adm-eff"><summary>Effacer une session</summary><p>Les noms, les réponses et les votes de « ' + esc(session) + " » seront effacés définitivement, et ses PDF mis à la corbeille de votre Drive. Pour confirmer, recopiez son nom.</p><form data-form-eff><input aria-label=\"Nom de la session à effacer\" autocomplete=\"off\"><button class=\"btn small danger\" type=\"submit\">Effacer cette session</button></form></details></section>";
    zone.innerHTML = h; brancher();
  }
  function forcer() { if (document.activeElement && document.activeElement.blur) document.activeElement.blur(); $$("details[data-code] textarea", zone).forEach(function (t) { t.defaultValue = t.value; }); rendu(); }
  function ouvrirPdf(p, nom, b) {
    var w = window.open("", "_blank"), t = b.textContent; b.disabled = true; b.textContent = "Préparation…";   // onglet ouvert pendant le clic, sinon il est bloqué
    p.then(function (d) { var u = URL.createObjectURL(d.output("blob")); if (w) w.location = u; else d.save(nom); }).catch(function () { if (w) w.close(); info("Le PDF n'a pas pu être préparé.", true); }).finally(function () { b.disabled = false; b.textContent = t; });
  }
  function brancher() {
    $("[data-session]").addEventListener("change", function (e) { session = e.target.value; forcer(); });
    $("[data-maj]").addEventListener("click", function () { info("Actualisation…"); charger(); });
    $("[data-sortir]").addEventListener("click", function () { mdp = null; L = null; session = null; try { sessionStorage.removeItem(S); localStorage.removeItem(S); } catch (e) {} connexion(); });
    $$("[data-at]").forEach(function (b) { b.addEventListener("click", function () { at = parseInt(b.dataset.at, 10); forcer(); }); });
    $("[data-projeter]").addEventListener("click", projeter);
    $("[data-pdf-tous]").addEventListener("click", function (e) { ouvrirPdf(window.CPE_PDF.atelier(A(), avecReponses(), session), "atelier-" + at + "-toutes-les-equipes.pdf", e.currentTarget); });
    $$("[data-pdf-eq]").forEach(function (b) { b.addEventListener("click", function () { var e = equipes().filter(function (x) { return x.code === b.dataset.pdfEq; })[0], t = travail(e.code); ouvrirPdf(window.CPE_PDF.equipe(A(), e, val(t), t.rendu), "atelier-" + at + "-" + e.code + ".pdf", b); }); });
    $$("[data-ret]").forEach(function (b) {
      b.addEventListener("click", function () { var d = b.closest("[data-code]"), n = at; agir("retour", { code: d.dataset.code, atelier: n, statut: b.dataset.ret, retour: $("textarea", d).value }, "Retour envoyé à l'équipe.").then(function (r) { L.travaux = L.travaux.map(function (t) { return t.cle === r.travail.cle ? r.travail : t; }); forcer(); info("Retour envoyé à l'équipe."); }).catch(function () {}); });
    });
    var conf = function (d, ok) { agir("config", d, ok).then(function (r) { L.config = r.config; forcer(); info(ok || "Enregistré."); }).catch(function () {}); };
    $("[data-etape]").addEventListener("change", function (e) { conf({ pilote: { atelier: at, etape: e.target.value } }); });
    $$("[data-seq]").forEach(function (b) { b.addEventListener("click", function () { conf({ pilote: { atelier: at, seq: b.dataset.seq === "x" ? null : b.dataset.seq } }, "Événement envoyé."); }); });
    $("[data-form-session]").addEventListener("submit", function (e) { e.preventDefault(); var n = $("input", e.currentTarget).value.trim(); if (n) { session = null; agir("config", { session: n }).then(function (r) { L.config = r.config; session = r.config.session; forcer(); }).catch(function () { session = L.config.session; }); } });
    $("[data-ouvert]").addEventListener("change", function (e) { conf({ ouvert: e.target.checked }, e.target.checked ? "Envois ouverts." : "Envois fermés."); });
    $("[data-form-eff]").addEventListener("submit", function (e) { e.preventDefault(); var s = session; agir("effacer", { session: s, confirmation: $("input", e.currentTarget).value.trim() }, "Session effacée.").then(function () { session = null; $$("input", zone).forEach(function (x) { x.blur(); }); charger(); }).catch(function () {}); });
  }

  /* ---------- Projection : une question, toutes les réponses côte à côte ---------- */
  function projeter() {
    var R = avecReponses(), Q = A().travaux.filter(function (q) { return R.some(function (x) { return window.CPE_PDF.reponse(q, x.val).length; }); }), i = 0, taille = 1.35, cache = false;
    if (!Q.length) return;
    var d = document.createElement("dialog"); d.className = "proj"; d.setAttribute("aria-label", "Projection des réponses");
    d.innerHTML = '<div class="proj-bar"><span data-cpt></span><div><button class="btn small ghost" type="button" data-moins>A−</button><button class="btn small ghost" type="button" data-plus>A+</button><button class="btn small ghost" type="button" data-noms>Masquer les noms</button><button class="btn small ghost" type="button" data-av aria-label="Question précédente">←</button><button class="btn small ghost" type="button" data-ap aria-label="Question suivante">→</button><button class="btn small" type="button" data-f>Fermer</button></div></div><div class="proj-corps"></div>';
    document.body.appendChild(d); d.showModal();
    var corps = $(".proj-corps", d);
    var voir = function () {
      var q = Q[i], c = R.map(function (x) { return { x: x, r: window.CPE_PDF.reponse(q, x.val) }; }).filter(function (o) { return o.r.length; });
      $("[data-cpt]", d).textContent = "Atelier " + at + " · question " + (i + 1) + " / " + Q.length;
      corps.innerHTML = '<p class="slide-kicker">Étape ' + q.e + " · " + esc(q.et) + "</p><h2>" + esc(q.q) + "</h2>" + (q.d ? '<p class="proj-sous">' + q.d.map(esc).join(" · ") + "</p>" : "") + '<div class="proj-grille n' + Math.min(3, c.length) + '" style="font-size:' + taille + 'rem">' + c.map(function (o) { return "<article><h3>" + (cache ? "Équipe " + o.x.num : esc(o.x.nom)) + "</h3>" + o.r.map(function (b) { return "<p>" + (b[0] ? "<strong>" + esc(b[0]) + "</strong><br>" : "") + esc(b[1]).replace(/\n/g, "<br>") + "</p>"; }).join("") + "</article>"; }).join("") + "</div>";
      corps.scrollTop = 0; $("[data-av]", d).disabled = i === 0; $("[data-ap]", d).disabled = i === Q.length - 1;
    };
    var va = function (k) { var j = Math.max(0, Math.min(Q.length - 1, i + k)); if (j !== i) { i = j; voir(); } };
    $("[data-moins]", d).addEventListener("click", function () { taille = Math.max(.9, taille - .15); voir(); });
    $("[data-plus]", d).addEventListener("click", function () { taille = Math.min(2.6, taille + .15); voir(); });
    $("[data-noms]", d).addEventListener("click", function (e) { cache = !cache; e.currentTarget.textContent = cache ? "Afficher les noms" : "Masquer les noms"; voir(); });
    $("[data-av]", d).addEventListener("click", function () { va(-1); }); $("[data-ap]", d).addEventListener("click", function () { va(1); });
    $("[data-f]", d).addEventListener("click", function () { d.close(); });
    d.addEventListener("keydown", function (e) { if (e.key === "ArrowRight" || e.key === "PageDown") { va(1); e.preventDefault(); } if (e.key === "ArrowLeft" || e.key === "PageUp") { va(-1); e.preventDefault(); } });
    d.addEventListener("close", function () { d.remove(); }); voir();
  }

  if (ACTIF && mdp) { zone.innerHTML = '<p class="muted">Ouverture…</p>'; charger(true); } else connexion();
  setInterval(function () { if (L && document.visibilityState === "visible" && !$("dialog[open]")) charger(); }, 30000);
})();
