/**
 * Entrer dans le métier de CPE · réception des travaux des équipes.
 *
 * Ce script reçoit les réponses des équipes, range les PDF dans votre Google
 * Drive et alimente l'espace d'administration du site.
 * Mode d'emploi pas à pas : INSTALLATION.md
 *
 * ⚠ Ne recopiez jamais le mot de passe d'administration dans le dépôt GitHub :
 *   il s'écrit seulement ici, dans l'éditeur Apps Script.
 */
var REGLAGES = {
  MOT_DE_PASSE_ADMIN: 'A_REMPLACER',     // au moins 10 caractères
  COURRIEL_NOTIFICATION: '',             // facultatif : reçoit chaque PDF en pièce jointe
  NOM_DOSSIER: 'Formation CPE - Travaux'
};

var MAX_MEMBRES = 4, MAX_CHAMP = 6000, MAX_JSON = 48000, MAX_PDF = 6000000, MAX_EQUIPES = 200;
var ENT = {
  Equipes: ['Code', 'Session', 'Établissement', 'Membres', 'Créée le', 'Données'],
  Travaux: ['Clé', 'Session', 'Atelier', 'Équipe', 'État', 'Mis à jour', 'Données'],
  Votes: ['Clé', 'Session', 'Atelier', 'Données']
};

/* ---------- À lancer une fois ---------- */
function installer() {
  if (REGLAGES.MOT_DE_PASSE_ADMIN === 'A_REMPLACER' || norm_(REGLAGES.MOT_DE_PASSE_ADMIN).length < 10) {
    throw new Error('Remplacez d\'abord MOT_DE_PASSE_ADMIN par un mot de passe d\'au moins 10 caractères.');
  }
  classeur_(); dossier_();
  Logger.log('Installation terminée. Classeur : ' + classeur_().getUrl());
}

/* ---------- Entrées web ---------- */
function doGet() { return json_({ ok: true, service: 'cpe', version: 1 }); }

function doPost(e) {
  try {
    var r = JSON.parse(e.postData.contents);
    var f = ACTIONS[r.action];
    if (!f) return json_({ ok: false, erreur: 'Action inconnue.' });
    if (r.action.indexOf('admin.') === 0) verifierAdmin_(r.mdp);
    var out = f(r) || {}; out.ok = true;
    return json_(out);
  } catch (x) {
    return json_({ ok: false, erreur: x && x.public_ ? x.message : 'Le serveur n\'a pas pu traiter la demande. Réessayez.', code: x && x.code_ });
  }
}

var ACTIONS = {
  'equipe.creer': function (r) {
    return verrou_(function () {
      var c = config_();
      if (!c.ouvert) refus_('Les envois sont fermés pour le moment.', 'ferme');
      var eq = lireEquipe_(r), t = table_('Equipes');
      if (t.lignes.length >= MAX_EQUIPES) refus_('Trop d\'équipes enregistrées : prévenez le formateur.');
      var code; do { code = code_(); } while (t.index[code]);
      var o = { code: code, session: c.session, etab: eq.etab, membres: eq.membres, cree: maintenant_() };
      ecrire_('Equipes', code, [code, o.session, o.etab, noms_(o), o.cree], o);
      return { equipe: o };
    });
  },
  'equipe.rejoindre': function (r) { return { equipe: equipe_(r.code) }; },
  'equipe.modifier': function (r) {
    return verrou_(function () {
      var o = equipe_(r.code), n = lireEquipe_(r); o.etab = n.etab; o.membres = n.membres;
      ecrire_('Equipes', o.code, [o.code, o.session, o.etab, noms_(o), o.cree], o);
      return { equipe: o };
    });
  },
  /* Enregistre les changements d'un appareil et renvoie ce que l'équipe a écrit. */
  'synchro': function (r) {
    var o = equipe_(r.code), n = atelier_(r.atelier), conflits = {};
    var ch = Array.isArray(r.changements) ? r.changements.slice(0, 120) : [];
    var w;
    if (ch.length) {
      w = verrou_(function () { var t = travail_(o, n); conflits = appliquer_(t, ch, n, r.qui); garder_(t); return t; });
    } else { w = travail_(o, n); }
    return vue_(w, conflits, n);
  },
  'rendre': function (r) {
    if (!config_().ouvert) refus_('Les envois sont fermés pour le moment.', 'ferme');
    var o = equipe_(r.code), n = atelier_(r.atelier), pdf = String(r.pdf || '');
    if (pdf.length > MAX_PDF) refus_('Le PDF est trop lourd.');
    var octets = null;
    if (pdf) {
      octets = Utilities.base64Decode(pdf);
      if (!(octets[0] === 37 && octets[1] === 80 && octets[2] === 68 && octets[3] === 70)) refus_('Le fichier reçu n\'est pas un PDF.');
    }
    return verrou_(function () {
      var t = travail_(o, n), conflits = appliquer_(t, Array.isArray(r.changements) ? r.changements.slice(0, 120) : [], n, r.qui);
      if (!Object.keys(t.champs).some(function (k) { return t.champs[k].v; })) refus_('Votre travail est vide : écrivez au moins une réponse.');
      if (octets) {
        var nom = propre_(o.session + ' - Atelier ' + n + ' - ' + o.etab + ' - ' + o.membres.map(function (m) { return m.nom; }).join(' ') + ' - ' + o.code) + '.pdf';
        var blob = Utilities.newBlob(octets, 'application/pdf', nom), dos = sousDossier_(sousDossier_(dossier_(), propre_(o.session)), 'Atelier ' + n);
        var f = dos.createFile(blob);
        if (t.pdf) { try { DriveApp.getFileById(t.pdf).setTrashed(true); } catch (x) {} }   // seule la dernière version reste
        t.pdf = f.getId(); t.pdfUrl = f.getUrl();
        if (REGLAGES.COURRIEL_NOTIFICATION) {
          try { MailApp.sendEmail(REGLAGES.COURRIEL_NOTIFICATION, 'Formation CPE · atelier ' + n + ' · ' + propre_(o.etab), 'Travail reçu de : ' + noms_(o) + '\nÉtablissement : ' + o.etab, { attachments: [blob] }); } catch (x) {}
        }
      }
      t.etat = 'rendu'; t.rendu = maintenant_(); t.envois = (t.envois || 0) + 1; t.statut = 'a-lire';
      garder_(t);
      return vue_(t, conflits, n);
    });
  },
  'vote': function (r) {
    return verrou_(function () {
      var c = config_(), n = atelier_(r.atelier), v = court_(r.vote, 12), opt = court_(r.option, 200), ap = court_(r.appareil, 40);
      if (!c.ouvert || !v || !ap || !opt) return {};
      if (table_('Votes').lignes.length > 5000) return {};
      var cle = [c.session, n, v, ap].join('|');
      ecrire_('Votes', cle, [cle, c.session, 'Atelier ' + n], { session: c.session, atelier: n, vote: v, question: court_(r.question, 200), option: opt });
      return {};
    });
  },

  /* ---------- Administration ---------- */
  'admin.liste': function () {
    var c = config_();
    return {
      config: c, dossier: dossier_().getUrl(),
      equipes: table_('Equipes').lignes.map(function (l) { return l.o; }),
      travaux: table_('Travaux').lignes.map(function (l) { return l.o; }),
      votes: table_('Votes').lignes.map(function (l) { return l.o; })
    };
  },
  'admin.retour': function (r) {
    return verrou_(function () {
      var o = equipe_(r.code), t = travail_(o, atelier_(r.atelier));
      if (['a-lire', 'lu', 'a-reprendre', 'valide'].indexOf(r.statut) < 0) refus_('Statut inconnu.');
      t.statut = r.statut; t.retour = court_(r.retour, 3000); t.retourLe = maintenant_(); garder_(t);
      return { travail: t };
    });
  },
  'admin.config': function (r) {
    return verrou_(function () {
      var c = config_();
      if (r.session !== undefined) { c.session = propre_(court_(r.session, 60)); if (!c.session) refus_('Donnez un nom à la session.'); }
      if (r.ouvert !== undefined) c.ouvert = !!r.ouvert;
      if (r.pilote) {
        var n = atelier_(r.pilote.atelier), p = c.pilote[String(n)] || {};
        if (r.pilote.etape !== undefined) p.etape = Math.max(0, Math.min(9, parseInt(r.pilote.etape, 10) || 0));
        if (r.pilote.seq !== undefined) p.seq = r.pilote.seq === null ? null : Math.max(0, Math.min(30, parseInt(r.pilote.seq, 10) || 0));
        c.pilote[String(n)] = p;
      }
      PropertiesService.getScriptProperties().setProperty('config', JSON.stringify(c));
      return { config: c };
    });
  },
  /* Met à la corbeille les PDF et efface les lignes d'une session. */
  'admin.effacer': function (r) {
    return verrou_(function () {
      var s = String(r.session || ''), nb = 0;
      if (!s || r.confirmation !== s) refus_('Confirmation incorrecte : rien n\'a été effacé.');
      table_('Travaux').lignes.forEach(function (l) { if (l.o.session === s && l.o.pdf) { try { DriveApp.getFileById(l.o.pdf).setTrashed(true); } catch (x) {} } });
      ['Travaux', 'Votes', 'Equipes'].forEach(function (nom) {
        var f = feuille_(nom), L = table_(nom).lignes;
        for (var i = L.length - 1; i >= 0; i--) if (L[i].o.session === s) { f.deleteRow(L[i].ligne); nb++; }
      });
      return { effaces: nb };
    });
  }
};

/* ---------- Travaux ---------- */
function travail_(o, n) {
  var l = trouver_('Travaux', o.code + '-' + n);
  return l || { cle: o.code + '-' + n, code: o.code, session: o.session, atelier: n, champs: {}, etat: 'en-cours' };
}
function appliquer_(t, ch, n, qui) {
  var conflits = {}, prefixe = 'a' + n + ':';
  ch.forEach(function (c) {
    var k = String(c.k || '');
    if (k.indexOf(prefixe) !== 0 || !/^a\d:[a-z0-9:]{1,40}$/i.test(k)) return;
    var a = t.champs[k] || { v: '', r: 0 }, v = String(c.v === undefined || c.v === null ? '' : c.v);
    if (v.length > MAX_CHAMP) refus_('Une réponse dépasse ' + MAX_CHAMP + ' caractères : raccourcissez-la.', 'long');
    if (a.v === v) return;
    if ((parseInt(c.r, 10) || 0) !== a.r && a.v) { conflits[k] = true; return; }   // écrit entre-temps par un coéquipier
    t.champs[k] = { v: v, r: a.r + 1, par: court_(qui, 60) };
  });
  t.maj = maintenant_();
  return conflits;
}
function garder_(t) {
  var o = equipe_(t.code);
  ecrire_('Travaux', t.cle, [t.cle, t.session, 'Atelier ' + t.atelier, o.etab + ' · ' + noms_(o), t.etat, t.maj || maintenant_()], t);
}
function vue_(t, conflits, n) {
  return { champs: t.champs, conflits: conflits || {}, etat: t.etat, rendu: t.rendu || '', statut: t.statut || '', retour: t.retour || '', retourLe: t.retourLe || '',
    pilote: config_().pilote[String(n)] || {} };
}

/* ---------- Réglages et contrôle d'accès ---------- */
function config_() {
  var c = {}; try { c = JSON.parse(PropertiesService.getScriptProperties().getProperty('config') || '{}'); } catch (x) {}
  return { session: c.session || 'Session 1', ouvert: c.ouvert !== false, pilote: c.pilote || {} };
}
function verifierAdmin_(mdp) {
  var cache = CacheService.getScriptCache(), nb = parseInt(cache.get('echecs') || '0', 10);
  if (REGLAGES.MOT_DE_PASSE_ADMIN === 'A_REMPLACER') refus_('Le mot de passe d\'administration n\'est pas encore défini dans le script.', 'mdp');
  if (nb >= 30) refus_('Trop d\'essais. Réessayez dans dix minutes.', 'mdp');
  if (norm_(mdp) !== norm_(REGLAGES.MOT_DE_PASSE_ADMIN)) {
    cache.put('echecs', String(nb + 1), 600); Utilities.sleep(800);
    refus_('Mot de passe incorrect.', 'mdp');
  }
}

/* ---------- Équipes ---------- */
function lireEquipe_(r) {
  var etab = court_(r.etab, 120), m = (Array.isArray(r.membres) ? r.membres : []).slice(0, MAX_MEMBRES + 1).map(function (x) {
    return { prenom: court_(x && x.prenom, 50), nom: court_(x && x.nom, 60) };
  }).filter(function (x) { return x.prenom || x.nom; });
  if (!etab) refus_('Indiquez votre établissement.');
  if (!m.length || m.some(function (x) { return !x.prenom || !x.nom; })) refus_('Indiquez le prénom et le nom de chaque membre.');
  if (m.length > MAX_MEMBRES) refus_('Une équipe compte quatre personnes au plus.');
  return { etab: etab, membres: m };
}
function equipe_(code) {
  var c = String(code || '').toUpperCase().replace(/[^A-Z]/g, ''), o = c && trouver_('Equipes', c);
  if (!o) refus_('Ce code d\'équipe n\'existe pas.', 'equipe');
  return o;
}
function noms_(o) { return o.membres.map(function (m) { return m.prenom + ' ' + m.nom; }).join(', '); }
function code_() { var a = 'ABCDEFGHJKLMNPQRSTUVWXYZ', s = ''; for (var i = 0; i < 6; i++) s += a.charAt(Math.floor(Math.random() * a.length)); return s; }
function atelier_(n) { n = parseInt(n, 10); if (!(n >= 1 && n <= 9)) refus_('Atelier inconnu.'); return n; }

/* ---------- Classeur et Drive ---------- */
function classeur_() {
  var p = PropertiesService.getScriptProperties(), id = p.getProperty('classeur');
  if (id) return SpreadsheetApp.openById(id);
  var c = SpreadsheetApp.create('Formation CPE - Données'); p.setProperty('classeur', c.getId());
  try { DriveApp.getFileById(c.getId()).moveTo(dossier_()); } catch (x) {}
  return c;
}
function feuille_(nom) {
  var c = classeur_(), f = c.getSheetByName(nom);
  if (!f) { f = c.insertSheet(nom); f.appendRow(ENT[nom]); f.setFrozenRows(1); }
  return f;
}
function table_(nom) {
  var f = feuille_(nom), d = f.getDataRange().getValues(), col = ENT[nom].length - 1, L = [], idx = {};
  for (var i = 1; i < d.length; i++) {
    try { var o = JSON.parse(d[i][col]); L.push({ ligne: i + 1, o: o }); idx[String(d[i][0])] = i + 1; } catch (x) {}
  }
  return { lignes: L, index: idx };
}
function ligne_(f, cle) {
  var n = f.getLastRow(); if (n < 2) return 0;
  var v = f.getRange(2, 1, n - 1, 1).getValues();
  for (var i = 0; i < v.length; i++) if (String(v[i][0]) === cle) return i + 2;
  return 0;
}
function trouver_(nom, cle) {
  var f = feuille_(nom), l = ligne_(f, cle); if (!l) return null;
  return JSON.parse(f.getRange(l, ENT[nom].length, 1, 1).getValues()[0][0]);
}
function ecrire_(nom, cle, cols, o) {
  var j = JSON.stringify(o); if (j.length > MAX_JSON) refus_('Votre travail est trop long pour être enregistré : raccourcissez quelques réponses.', 'long');
  var f = feuille_(nom), v = cols.map(sur_); while (v.length < ENT[nom].length - 1) v.push(''); v.push(j);
  var l = ligne_(f, cle);
  if (l) f.getRange(l, 1, 1, v.length).setValues([v]); else f.appendRow(v);
}
/* Un texte qui commence par = + - @ ne doit jamais devenir une formule. */
function sur_(x) { x = String(x === undefined || x === null ? '' : x); return /^[=+\-@\t\r']/.test(x) ? "'" + x : x; }
function dossier_() {
  var p = PropertiesService.getScriptProperties(), id = p.getProperty('dossier');
  if (id) return DriveApp.getFolderById(id);
  var d = DriveApp.createFolder(REGLAGES.NOM_DOSSIER); p.setProperty('dossier', d.getId()); return d;
}
function sousDossier_(d, nom) { var it = d.getFoldersByName(nom); return it.hasNext() ? it.next() : d.createFolder(nom); }

/* ---------- Outils ---------- */
function verrou_(f) {
  var l = LockService.getScriptLock();
  if (!l.tryLock(20000)) refus_('Beaucoup d\'équipes écrivent en même temps. Réessayez dans quelques secondes.', 'occupe');
  try { var r = f(); SpreadsheetApp.flush(); return r; } finally { l.releaseLock(); }
}
function refus_(m, code) { var x = new Error(m); x.public_ = true; x.code_ = code || ''; throw x; }
function court_(x, n) { return String(x === undefined || x === null ? '' : x).replace(/[\u0000-\u0008\u000b-\u001f]/g, ' ').trim().slice(0, n); }
function propre_(x) { return String(x).replace(/[\\\/:*?"<>|#%&{}\r\n]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 150); }
function norm_(x) { return String(x || '').replace(/\s+/g, '').toUpperCase(); }
function maintenant_() { return new Date().toISOString(); }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
