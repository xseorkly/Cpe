/* Entrer dans le métier de CPE — travail d'équipe : inscription, partage, envoi au formateur.
   Les notes personnelles (sans data-team) ne quittent jamais le navigateur. */
(function () {
  "use strict";
  var P = "cpe3:", at = document.querySelector("[data-atelier]"); if (!at) return;
  var N = parseInt(at.dataset.atelier, 10), ETAPES = parseInt(at.dataset.steps, 10);
  var A = window.CPE_DATA.ateliers[N - 1], URL_ = ((window.CPE_CONFIG || {}).script || "").trim(), ACTIF = /^https?:\/\//.test(URL_);
  var get = function (k) { try { return localStorage.getItem(P + k); } catch (e) { return null; } };
  var set = function (k, v) { try { localStorage.setItem(P + k, v); return true; } catch (e) { return false; } };
  var del = function (k) { try { localStorage.removeItem(P + k); } catch (e) {} };
  var cles = function (pre) { var o = []; try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (k.indexOf(P + pre) === 0) o.push(k.slice(P.length)); } } catch (e) {} return o; };
  var $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var estEquipe = function (k) { return /^note:a\d:(e\d|cal):/.test(k); };
  var champs = $$("textarea[data-team]"), eq = null, vue = {}, enCours = null, encore = false, minuteur, message = "";
  try { eq = JSON.parse(get("eq") || "null"); } catch (e) {}

  function api(action, d) {
    // text/plain : pas de requête préalable, que Google Apps Script ne sait pas traiter
    var ctl = window.AbortController ? new AbortController() : null, tm = setTimeout(function () { if (ctl) ctl.abort(); }, 45000);
    return fetch(URL_, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(Object.assign({ action: action }, d)), signal: ctl ? ctl.signal : undefined })
      .then(function (r) { return r.json(); }).then(function (r) { if (!r.ok) { var x = new Error(r.erreur || "Envoi impossible."); x.code = r.code; x.connu = true; throw x; } return r; })
      .finally(function () { clearTimeout(tm); });
  }
  var lisible = function (e) { return e && e.connu ? e.message : "Connexion impossible pour le moment. Vos réponses restent enregistrées sur cet appareil."; };
  var qui = function () { return eq && eq.membres.map(function (m) { return m.prenom; }).join(", "); };

  /* ---------- Partage ---------- */
  function dirty(n) { return cles("dirty:a" + n + ":").map(function (k) { return k.slice(6); }); }
  function marquerTout() { cles("note:").forEach(function (k) { if (estEquipe(k)) { del("rev:" + k.slice(5)); set("dirty:" + k.slice(5), "1"); } }); }
  function vider() { cles("note:").filter(estEquipe).forEach(del); ["dirty:", "rev:", "envoi:"].forEach(function (p) { cles(p).forEach(del); }); champs.forEach(function (t) { t.value = ""; }); vue = {}; }
  function changements(n) { return dirty(n).map(function (k) { return { k: k, v: get("note:" + k) || "", r: parseInt(get("rev:" + k) || "0", 10) }; }); }
  function ecran(k, v) {
    var t = champs.filter(function (x) { return x.dataset.note === k; })[0]; if (!t || t.value === v) return;
    var a = t.selectionStart, b = t.selectionEnd, foc = document.activeElement === t; t.value = v; if (foc) t.setSelectionRange(Math.min(a, v.length), Math.min(b, v.length));
  }
  function recevoir(r, envoyes) {
    var env = {}; envoyes.forEach(function (c) { env[c.k] = c.v; });
    Object.keys(r.champs).forEach(function (k) {
      var s = r.champs[k], local = get("note:" + k) || "", sale = get("dirty:" + k);
      if (r.conflits[k]) {   // un coéquipier a écrit entre-temps : on garde les deux versions
        var v = !local || s.v.indexOf(local) > -1 ? s.v : local.indexOf(s.v) > -1 ? local : s.v + "\n\n[Autre version, à fusionner]\n" + local;
        set("rev:" + k, String(s.r)); if (v) set("note:" + k, v); ecran(k, v);
        if (v === s.v) del("dirty:" + k); else encore = true;
        return;
      }
      set("rev:" + k, String(s.r));
      if (sale && env[k] !== undefined && env[k] === local) { del("dirty:" + k); sale = null; }
      if (!sale && s.v !== local) { if (s.v) set("note:" + k, s.v); else del("note:" + k); ecran(k, s.v); }
    });
    envoyes.forEach(function (c) { if (!r.champs[c.k] && !c.v && !(get("note:" + c.k))) del("dirty:" + c.k); });
  }
  function assurer() {
    if (eq.code) return Promise.resolve();
    return api("equipe.creer", eq).then(function (r) { eq = r.equipe; set("eq", JSON.stringify(eq)); marquerTout(); panneau(); });
  }
  function synchro() {
    if (!ACTIF || !eq) return Promise.resolve();
    if (enCours) { encore = true; return enCours; }
    encore = false; etat("Partage en cours…");
    enCours = assurer().then(function () {
      var autres = []; for (var i = 1; i <= 9; i++) if (i !== N && dirty(i).length) autres.push(i);
      return autres.reduce(function (p, i) { return p.then(function () { var c = changements(i); return api("synchro", { code: eq.code, atelier: i, qui: qui(), changements: c }).then(function (r) { recevoir(r, c); }); }); }, Promise.resolve());
    }).then(function () {
      var c = changements(N);
      return api("synchro", { code: eq.code, atelier: N, qui: qui(), changements: c }).then(function (r) { recevoir(r, c); maj(r); etat("Partagé avec l'équipe à " + heure()); });
    }).catch(function (e) {
      if (e.code === "equipe") { eq = null; del("eq"); message = "Votre équipe n'est plus enregistrée (session effacée ?). Inscrivez-la à nouveau : vos réponses sont toujours là."; panneau(); envoi(); }
      etat(lisible(e), true);
    }).finally(function () { enCours = null; if (encore) { encore = false; clearTimeout(minuteur); minuteur = setTimeout(synchro, 1500); } });
    return enCours;
  }
  function maj(r) {
    vue = r; var p = r.pilote || {};
    $$("[data-next]", at).forEach(function (b) {
      var cible = b.dataset.next === "fin" ? ETAPES + 1 : parseInt(b.dataset.next, 10), bloque = p.etape > 0 && cible > p.etape;
      if (!b.dataset.txt) b.dataset.txt = b.textContent;
      b.disabled = bloque; b.textContent = bloque ? "Le formateur ouvrira l'étape suivante" : b.dataset.txt;
    });
    document.dispatchEvent(new CustomEvent("cpe:seq", { detail: p.seq == null ? null : p.seq }));
    envoi();
  }
  var heure = function (iso) { return (iso ? new Date(iso) : new Date()).toLocaleTimeString("fr-FR", { hour: "2-digit", minute: "2-digit" }); };
  var jour = function (iso) { return new Date(iso).toLocaleDateString("fr-FR", { day: "numeric", month: "long" }) + " à " + heure(iso); };
  function etat(t, err) { $$("[data-etat]").forEach(function (e) { e.textContent = t; e.classList.toggle("err", !!err); }); }

  champs.forEach(function (t) {
    t.addEventListener("input", function () { set("dirty:" + t.dataset.note, "1"); clearTimeout(minuteur); minuteur = setTimeout(synchro, 3000); controles(); });
  });

  /* ---------- Inscription ---------- */
  var boite = $("[data-equipe]");
  function panneau(edition) {
    if (!eq || edition) {
      var m = eq ? eq.membres : [], l = "";
      for (var i = 0; i < 4; i++) l += '<div class="eq-row"><label><span>Prénom' + (i ? "" : " *") + '</span><input data-p maxlength="50" autocomplete="off" value="' + esc(m[i] && m[i].prenom) + '"></label><label><span>Nom' + (i ? "" : " *") + '</span><input data-n maxlength="60" autocomplete="off" value="' + esc(m[i] && m[i].nom) + '"></label></div>';
      boite.innerHTML = '<div class="eq-head"><p class="label">Avant de commencer</p><h2>' + (eq ? "Modifier notre équipe" : "Qui travaille ensemble ?") + '</h2><p class="muted">De une à quatre personnes. Vos noms et votre établissement figureront sur le travail envoyé au formateur.</p></div>' +
        (message ? '<p class="eq-msg">' + esc(message) + "</p>" : "") +
        '<form data-eq-form><label class="eq-etab"><span>Établissement *</span><input data-e maxlength="120" value="' + esc(eq && eq.etab) + '" placeholder="Ville et nom de l\'établissement"></label>' + l +
        '<p class="lock-err" role="alert" hidden></p><div class="actions"><button class="btn" type="submit">' + (eq ? "Enregistrer" : "Commencer l'atelier") + "</button>" + (eq ? '<button class="btn ghost" type="button" data-annuler>Annuler</button>' : "") + "</div></form>" +
        (ACTIF && !eq ? '<details class="eq-join"><summary>Mon équipe est déjà inscrite sur un autre appareil</summary><form data-eq-join><label><span>Code de l\'équipe (6 lettres)</span><input data-c maxlength="8" autocapitalize="characters" autocomplete="off"></label><button class="btn small" type="submit">Rejoindre</button><p class="lock-err" role="alert" hidden></p></form></details>' : "") +
        (ACTIF ? '<p class="small muted">Vos noms, votre établissement et vos réponses d\'équipe sont transmis au formateur et conservés dans son espace Google Drive, le temps de la formation. Demandez-lui de les corriger ou de les effacer à tout moment.</p>' : '<p class="small muted">Ces informations restent sur cet appareil et figurent sur le PDF que vous remettez au formateur.</p>');
      message = "";
      $("[data-eq-form]", boite).addEventListener("submit", inscrire);
      var an = $("[data-annuler]", boite); if (an) an.addEventListener("click", function () { panneau(); });
      var j = $("[data-eq-join]", boite); if (j) j.addEventListener("submit", rejoindre);
      return;
    }
    boite.innerHTML = '<div class="eq-ok"><div><p class="label">Notre équipe</p><p class="eq-noms">' + esc(eq.membres.map(function (m) { return m.prenom + " " + m.nom; }).join(" · ")) + '</p><p class="small muted">' + esc(eq.etab) + "</p></div>" +
      (eq.code ? '<div class="eq-code"><span class="small">Code de l\'équipe</span><strong>' + esc(eq.code) + '</strong><span class="small muted">à saisir sur vos autres appareils</span></div>' : "") +
      '<div class="eq-btns"><button class="btn ghost small" type="button" data-modif>Modifier</button><button class="btn ghost small" type="button" data-quitter>Changer d\'équipe</button></div></div><p class="small eq-etat" data-etat aria-live="polite">' + (ACTIF ? "" : "Vos réponses sont enregistrées sur cet appareil.") + "</p>";
    $("[data-modif]", boite).addEventListener("click", function () { panneau(true); });
    var q = $("[data-quitter]", boite);
    q.addEventListener("click", function () {
      if (q.dataset.ok !== "1") { q.dataset.ok = "1"; q.textContent = cles("dirty:").length ? "Des réponses ne sont pas envoyées : confirmer ?" : "Confirmer le changement"; setTimeout(function () { q.dataset.ok = ""; q.textContent = "Changer d'équipe"; }, 5000); return; }
      vider(); eq = null; del("eq"); panneau(); envoi(); boite.scrollIntoView();
    });
  }
  function inscrire(e) {
    e.preventDefault(); var f = e.currentTarget, err = $(".lock-err", f), b = $("button[type=submit]", f);
    var m = $$(".eq-row", f).map(function (r) { return { prenom: $("[data-p]", r).value.trim(), nom: $("[data-n]", r).value.trim() }; }).filter(function (x) { return x.prenom || x.nom; });
    var etab = $("[data-e]", f).value.trim(), pb = !etab ? "Indiquez votre établissement." : !m.length || m.some(function (x) { return !x.prenom || !x.nom; }) ? "Indiquez le prénom et le nom de chaque membre." : "";
    err.hidden = !pb; err.textContent = pb; if (pb) return;
    var neuf = Object.assign({}, eq || {}, { etab: etab, membres: m }), finir = function (x) { eq = x; set("eq", JSON.stringify(eq)); panneau(); envoi(); };
    if (ACTIF && neuf.code) {
      b.disabled = true;
      api("equipe.modifier", neuf).then(function (r) { finir(r.equipe); }).catch(function (x) { b.disabled = false; err.hidden = false; err.textContent = lisible(x); });
      return;
    }
    finir(neuf); synchro();
  }
  function rejoindre(e) {
    e.preventDefault(); var f = e.currentTarget, err = $(".lock-err", f), b = $("button", f); b.disabled = true; err.hidden = true;
    var perdu = cles("note:").filter(estEquipe).length;
    if (perdu && f.dataset.ok !== "1") { f.dataset.ok = "1"; b.disabled = false; err.hidden = false; err.textContent = "Les réponses d'équipe déjà écrites sur cet appareil seront remplacées par celles de l'équipe. Appuyez à nouveau pour confirmer."; return; }
    api("equipe.rejoindre", { code: $("[data-c]", f).value }).then(function (r) { vider(); eq = r.equipe; set("eq", JSON.stringify(eq)); panneau(); return synchro(); })
      .catch(function (x) { b.disabled = false; err.hidden = false; err.textContent = lisible(x); });
  }

  /* ---------- Envoi au formateur ---------- */
  var rendre = $("[data-rendre]"), val = function (k) { return get("note:" + k) || ""; };
  function manquantes() {
    return A.travaux.filter(function (q) { return !(q.m && /q\d$/.test(q.k)) && !window.CPE_PDF.reponse(q, val).length; })
      .concat(function () { // mission au choix : au moins une réponse attendue
        var par = {}; A.travaux.forEach(function (q) { if (q.m && /q\d$/.test(q.k)) { par[q.e] = par[q.e] || { e: q.e, q: "Aucune mission renseignée", ok: false }; if (val(q.k).trim()) par[q.e].ok = true; } });
        return Object.keys(par).map(function (k) { return par[k]; }).filter(function (x) { return !x.ok; });
      }()).sort(function (a, b) { return a.e - b.e; });
  }
  function envoi() {
    var m = manquantes(), fait = vue.rendu, st = { "a-lire": "Reçu, pas encore lu", lu: "Lu par le formateur", "a-reprendre": "À reprendre", valide: "Validé" }[vue.statut];
    var modifie = fait && dirty(N).length;
    rendre.innerHTML = '<div class="rendre-in"><p class="label">Notre travail d\'équipe</p><h3>' + (fait ? "Travail envoyé le " + jour(vue.rendu) : "Envoyer notre travail au formateur") + "</h3>" +
      (st && fait ? '<p><span class="puce p-' + esc(vue.statut) + '">' + st + "</span></p>" : "") + (vue.retour ? '<blockquote class="retour"><strong>Retour du formateur</strong><br>' + esc(vue.retour).replace(/\n/g, "<br>") + "</blockquote>" : "") +
      (m.length ? '<details class="manque"><summary>' + (m.length > 1 ? m.length + " questions sans réponse" : "Une question sans réponse") + "</summary><ul>" + m.map(function (q) { return "<li>Étape " + q.e + " · " + esc(q.q) + "</li>"; }).join("") + "</ul></details>" : '<p class="ok">Toutes les questions ont une réponse.</p>') +
      (eq ? "" : '<p class="eq-msg">Indiquez d\'abord vos noms et votre établissement, en haut de la page.</p>') +
      '<div class="actions">' + (ACTIF ? '<button class="btn big" type="button" data-envoyer' + (eq ? "" : " disabled") + ">" + (fait ? "Envoyer la nouvelle version" : "Envoyer notre travail") + "</button>" : "") +
      '<button class="btn ' + (ACTIF ? "ghost" : "") + '" type="button" data-pdf' + (eq ? "" : " disabled") + ">Télécharger notre PDF</button></div>" +
      (ACTIF ? "" : '<p class="small">L\'envoi en ligne n\'est pas encore activé : téléchargez votre PDF et remettez-le au formateur.</p>') +
      '<p class="small" data-envoi-etat role="status">' + (modifie ? "Vous avez modifié vos réponses depuis cet envoi." : "") + '</p><p class="small muted">Vos notes personnelles, votre positionnement et votre lettre ne sont pas envoyés.</p></div>';
    var e = $("[data-envoyer]", rendre), p = $("[data-pdf]", rendre), info = $("[data-envoi-etat]", rendre);
    p.addEventListener("click", function () {
      p.disabled = true; info.textContent = "Préparation du PDF…";
      window.CPE_PDF.equipe(A, eq, val).then(function (d) { d.save("atelier-" + N + "-" + (eq.code || "equipe").toLowerCase() + ".pdf"); info.textContent = ""; }).catch(function () { info.textContent = "Le PDF n'a pas pu être préparé. Rechargez la page et réessayez."; }).finally(function () { p.disabled = false; });
    });
    if (e) e.addEventListener("click", function () {
      if (m.length && e.dataset.ok !== "1") { e.dataset.ok = "1"; e.textContent = "Envoyer quand même"; $("details", rendre).open = true; info.textContent = "Il reste des questions sans réponse."; return; }
      e.disabled = true; info.textContent = "Envoi en cours…";
      (enCours || Promise.resolve()).then(synchro).then(assurer).then(function () { return window.CPE_PDF.equipe(A, eq, val); }).then(function (d) {
        var c = changements(N);
        return api("rendre", { code: eq.code, atelier: N, qui: qui(), changements: c, pdf: d.output("datauristring").split(",")[1] }).then(function (r) { recevoir(r, c); maj(r); $("[data-envoi-etat]", rendre).textContent = "C'est envoyé. Le formateur a reçu votre PDF."; });
      }).catch(function (x) { e.disabled = false; info.textContent = lisible(x); });
    });
  }

  /* ---------- Votes, cumulés pour le formateur ---------- */
  $$("input[data-vote]").forEach(function (r) {
    r.addEventListener("change", function () {
      if (!ACTIF) return; var ap = get("appareil"); if (!ap) { ap = Math.random().toString(36).slice(2) + Date.now().toString(36); set("appareil", ap); }
      api("vote", { atelier: N, vote: r.dataset.vote.split(":")[1], question: r.dataset.voteQ, option: r.value, appareil: ap }).catch(function () {});
    });
  });

  /* ---------- Contrôles sans solution (atelier 2 : calendrier ; atelier 4 : planning) ---------- */
  function controles() {
    $$("[data-controle]").forEach(function (z) {
      var out = $("[data-controle-out]", z), msg = [], v = function (r, c) { return get("note:" + $$("tbody tr", z)[r].children[c + 1].firstChild.dataset.note) || ""; };
      if (z.dataset.controle === "cal") {
        for (var r = 2; r < 11; r++) if (/élection|election/i.test(v(r, 0)) && !/report|retour|bilan|annul/i.test(v(r, 0))) { msg.push("Des élections apparaissent en " + $$("tbody th", z)[r].textContent.toLowerCase() + " : les élus siègent-ils à temps au premier conseil d'établissement ?"); break; }
      } else {
        var DISPO = { antoine: "1234", berenice: "123", camille: "124", david: "134", elsa: "234", fabien: "1234" }, BESOIN = [[0, 1, 4], [1, 2, 4], [1, 3, 4], [0, 2, 4]];
        var nb = {}, plein = false, sans = function (s) { return s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); }, maj_ = function (p) { return { antoine: "Antoine", berenice: "Bérénice", camille: "Camille", david: "David", elsa: "Elsa", fabien: "Fabien" }[p]; };
        for (var t = 0; t < 4; t++) {
          var vus = {}, manque = [];
          for (var c = 0; c < 5; c++) {
            var brut = sans(v(t, c)), pr = Object.keys(DISPO).filter(function (p) { return brut.indexOf(p) > -1; }); if (brut.trim()) plein = true;
            pr.forEach(function (p) {
              nb[p] = (nb[p] || 0) + 1; if (vus[p]) msg.push(maj_(p) + " tient deux postes en même temps à T" + (t + 1) + "."); vus[p] = 1;
              if (DISPO[p].indexOf(String(t + 1)) < 0) msg.push(maj_(p) + " n'est pas disponible à T" + (t + 1) + ".");
            });
            if (t === 0 && c === 0 && brut.trim() && brut.indexOf("ferm") < 0 && pr.length < 2) msg.push("Le portail du matin se tient à deux.");
            if (c === 0 && pr.length === 1 && pr[0] === "berenice" && t > 0) msg.push("Bérénice est seule au portail.");
            if (BESOIN[t].indexOf(c) > -1 && !brut.trim()) manque.push($$("thead th", z)[c + 1].textContent.toLowerCase());
          }
          if (Object.keys(vus).length && manque.length) msg.push("T" + (t + 1) + " : rien d'écrit pour " + manque.join(", ") + ".");
        }
        Object.keys(nb).forEach(function (p) { if (nb[p] > 2) msg.push(maj_(p) + " tient " + nb[p] + " postes : la règle est de deux au plus."); });
        if (plein && !msg.length) msg = ["ok"];
      }
      out.hidden = !msg.length; out.classList.toggle("bon", msg[0] === "ok");
      out.innerHTML = msg[0] === "ok" ? "Les règles vérifiées ici sont respectées. À vous de justifier vos choix." : msg.length ? "<strong>À vérifier</strong><ul>" + msg.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>" : "";
    });
  }

  $$("[data-next]", at).forEach(function (b) { b.addEventListener("click", function () { envoi(); synchro(); }); });
  // ouvre la mission déjà commencée
  $$("details.repondre").forEach(function (d) { if ($$("textarea", d).some(function (t) { return t.value.trim(); })) d.open = true; });
  panneau(); envoi(); controles();
  if (eq) synchro();
  setInterval(function () { if (eq && document.visibilityState === "visible") synchro(); }, 20000);
  document.addEventListener("visibilitychange", function () { if (eq && document.visibilityState === "visible") synchro(); });
})();
