# -*- coding: utf-8 -*-
"""Pages d'atelier (stagiaire et formateur) et diaporamas de bilan."""
import html as H

esc = H.escape
ARIA = ' aria-current="page"'

TYPE_CLASS = {
    "Texte officiel": "t-off", "Établissement": "t-eta", "Messages": "t-msg", "Témoignages": "t-tem",
    "Données": "t-don", "Observation": "t-obs", "Écrits professionnels": "t-ecr", "Article": "t-art",
    "Ressource": "t-res", "Simulation": "t-sim", "Rebondissement": "t-reb", "Situation": "t-sit", "Outil": "t-out",
}


import re as _re


def duree(C, a):
    """Temps indicatif d'un atelier : somme des étapes + bilan."""
    return sum(p["duree"] for p in a["phases"]) + C.BILAN_MIN


def lexify(C, html_txt):
    """Signale la première occurrence de chaque terme du lexique par une infobulle."""
    termes = []
    for t, (d, _n, alts) in C.LEXIQUE.items():
        for v in [t] + list(alts):
            flags = _re.I if v[:1].islower() else 0
            termes.append((t, d, _re.compile(r"(?<![\w-])" + _re.escape(v) + r"(?![\w-])", flags)))
    termes.sort(key=lambda x: -len(x[2].pattern))
    SKIP = {"a", "button", "textarea", "summary", "script", "style", "label", "legend", "h1", "h2", "h3", "h4",
            "abbr", "dfn", "option", "title", "dialog"}
    vus = set()
    out = []
    pile = []
    for part in _re.split(r"(<[^>]+>)", html_txt):
        if part.startswith("<"):
            m = _re.match(r"<(/?)([a-zA-Z0-9]+)", part)
            if m and m.group(2).lower() in SKIP and not part.endswith("/>"):
                if m.group(1):
                    if pile:
                        pile.pop()
                else:
                    pile.append(m.group(2).lower())
            out.append(part)
            continue
        if pile or not part.strip():
            out.append(part)
            continue
        morceaux = [H.unescape(part)]
        for t, d, rx in termes:
            if t in vus:
                continue
            for k, mo in enumerate(morceaux):
                if not isinstance(mo, str):
                    continue
                hit = rx.search(mo)
                if hit:
                    vus.add(t)
                    dfn = (f'<dfn class="lex" tabindex="0" data-def="{esc(d)}">{hit.group(0)}</dfn>',)
                    morceaux[k:k + 1] = [mo[:hit.start()], dfn, mo[hit.end():]]
                    break
        out.append("".join(esc(x, quote=False) if isinstance(x, str) else x[0] for x in morceaux))
    return "".join(out)


def fmt_min(m):
    h, mn = divmod(m, 60)
    return f"{h} h {mn:02d}" if h and mn else (f"{h} h" if h else f"{mn} min")


def doc_card(a, k, d, collapsible=False, open_=False):
    n = a["n"]
    tcls = TYPE_CLASS.get(d.get("type", ""), "")
    badge = f'<span class="doc-type {tcls}">{esc(d.get("type", "Document"))}</span>'
    body = f'<div class="doc-body">{d["html"].strip()}</div>'
    btn = f'<button class="btn ghost small" type="button" data-print-doc aria-label="Imprimer le document {k}">Imprimer</button>'
    if collapsible:
        g = d.get("groupe")
        return (f'<details class="doc doc-lib" id="a{n}-doc-{k}" data-groups="{g or ""}"{" open" if open_ else ""}>'
                f'<summary class="doc-head"><span class="doc-no">Document {k}</span><span class="doc-title">{esc(d["titre"])}</span>{badge}</summary>'
                f'{body}<div class="doc-foot">{btn}</div></details>')
    return (f'<article class="doc{" doc-reb" if d.get("type") == "Rebondissement" else ""}" id="a{n}-doc-{k}">'
            f'<header class="doc-head"><div><span class="doc-no">Document {k}</span><h4>{esc(d["titre"])}</h4></div>{badge}{btn}</header>'
            f'{body}</article>')


def inline_ids(a):
    s = set()
    for p in a["phases"]:
        s.update(p.get("docs", []))
    return s


def secret_ids(a):
    return {k for k, d in enumerate(a["docs"], 1) if d.get("secret")}


def slides_dialogue(a):
    """Insère un temps de parole des groupes et trois questions à la salle."""
    base = list(a["slides"])
    q = list(a.get("cloture", []))
    out = []
    apports = [x for x in base[2:] if x["t"] != "cle"]
    cut1, cut2 = 2 + max(1, len(apports) // 3), 2 + max(2, (2 * len(apports)) // 3)
    for i, sl in enumerate(base):
        out.append(sl)
        if i == 1:
            out.append(dict(t="dialogue", titre="À vous d'abord", texte="Par équipe, 5 minutes : pour chacun de ces points, qu'avez-vous décidé, et sur quel document vous êtes-vous appuyés ? Un porte-parole par équipe répond en une minute."))
        if i == cut1 and q:
            out.append(dict(t="q", texte=q.pop(0)))
        if i == cut2 and q:
            out.append(dict(t="q", texte=q.pop(0)))
    for rest in q:
        out.append(dict(t="q", texte=rest))
    return out


def slides_html(a):
    out = []
    slides = slides_dialogue(a)
    total = len(slides)
    for i, s in enumerate(slides):
        t = s["t"]
        src = f'<p class="slide-src">{esc(s["source"])}</p>' if s.get("source") else ""
        if t == "titre":
            inner = f'<p class="slide-kicker">Atelier {a["n"]} · Bilan</p><h3 class="slide-big">{esc(s["titre"])}</h3><p class="slide-sous">Bilan de l&#39;atelier {a["n"]} · {esc(a["titre"])}</p><p class="slide-q">« {esc(a["problematique"])} »</p>'
        elif t == "points":
            inner = f'<h3>{esc(s["titre"])}</h3><ul class="slide-list">' + "".join(f"<li>{esc(p)}</li>" for p in s["points"]) + "</ul>"
        elif t == "deux":
            (ta, la), (tb, lb) = s["a"], s["b"]
            col = lambda tt, ll, c: f'<div class="slide-col {c}"><h4>{esc(tt)}</h4><ul>' + "".join(f"<li>{esc(x)}</li>" for x in ll) + "</ul></div>"
            inner = f'<h3>{esc(s["titre"])}</h3><div class="slide-cols">{col(ta, la, "ca")}{col(tb, lb, "cb")}</div>'
        elif t == "etapes":
            inner = f'<h3>{esc(s["titre"])}</h3><ol class="slide-steps">' + "".join(f'<li><strong>{esc(l)}</strong><span>{esc(x)}</span></li>' for l, x in s["etapes"]) + "</ol>"
        elif t == "def":
            inner = f'<h3>{esc(s["titre"])}</h3><div class="slide-def"><p class="slide-term">{esc(s["terme"])}</p><p>{esc(s["definition"])}</p></div>'
        elif t == "dialogue":
            inner = f'<p class="slide-kicker">Bilan dialogué · les équipes d\'abord</p><h3 class="slide-big">{esc(s["titre"])}</h3><p class="slide-q">{esc(s["texte"])}</p>'
        elif t == "q":
            inner = f'<p class="slide-kicker">Question à la salle</p><p class="slide-cle">{esc(s["texte"])}</p><p class="slide-src">Une minute de réflexion, puis trois réponses.</p>'
        elif t == "cle":
            inner = f'<p class="slide-kicker">À retenir</p><p class="slide-cle">{esc(s["texte"])}</p>'
        else:
            raise ValueError(t)
        out.append(f'<section class="slide slide--{t}{" active" if i == 0 else ""}" aria-label="Diapositive {i + 1} sur {total}">{inner}{src}</section>')
    return "".join(out)


def _mot_de_passe():
    """Mot de passe de la formation, jamais écrit dans le dépôt.

    Il est lu dans la variable d'environnement CPE_MDP, sinon dans le fichier
    _build/.mot_de_passe (exclu du dépôt par .gitignore). Les espaces sont
    ignorés et la casse aussi, comme dans le navigateur.
    """
    import os
    v = os.environ.get("CPE_MDP")
    if not v:
        f = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".mot_de_passe")
        if os.path.exists(f):
            v = open(f, encoding="utf-8").read()
    if not v or not v.strip():
        raise SystemExit("Mot de passe absent : créez _build/.mot_de_passe ou définissez CPE_MDP.")
    return "".join(v.split()).upper()


MOT_DE_PASSE = _mot_de_passe()


def chiffrer(texte, mot_de_passe=MOT_DE_PASSE):
    """AES-GCM 256, clé dérivée par PBKDF2-SHA256 (200 000 itérations)."""
    import base64, json, os
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    sel, iv = os.urandom(16), os.urandom(12)
    cle = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=sel, iterations=200000).derive(mot_de_passe.encode())
    ct = AESGCM(cle).encrypt(iv, texte.encode("utf-8"), None)
    b = lambda x: base64.b64encode(x).decode()
    return json.dumps({"s": b(sel), "iv": b(iv), "ct": b(ct)})


def bilan_dialog(a):
    data = chiffrer(slides_html(a))
    return f"""<dialog class="bilan" aria-label="Bilan de l'atelier {a['n']}">
  <div class="bilan-bar"><strong>Bilan · Atelier {a['n']}</strong><span class="slidecount" aria-live="polite"></span>
    <div class="bilan-btns"><button class="btn small ghost" data-prev type="button" aria-label="Diapositive précédente" hidden>←</button><button class="btn small ghost" data-next-slide type="button" aria-label="Diapositive suivante" hidden>→</button><button class="btn small ghost" data-full type="button" hidden>Plein écran</button><button class="btn small ghost" data-lock type="button" hidden>Verrouiller</button><button class="btn small" data-close type="button">Fermer</button></div></div>
  <form class="bilan-lock" data-unlock action="#" onsubmit="return false">
    <p class="slide-kicker">Espace formateur</p>
    <h3>Ce bilan est réservé au formateur</h3>
    <p class="muted">Saisissez le mot de passe de la formation pour projeter le diaporama. Il reste mémorisé sur cet appareil jusqu'à ce que vous cliquiez sur « Verrouiller ».</p>
    <label for="pwd-{a['n']}" class="sr">Mot de passe</label>
    <div class="lock-row"><input id="pwd-{a['n']}" type="password" autocomplete="current-password" placeholder="Mot de passe" required><button class="btn" type="submit" data-unlock-btn>Déverrouiller</button></div>
    <p class="lock-err" role="alert" hidden>Mot de passe incorrect.</p>
  </form>
  <div class="slides" hidden></div>
  <div class="bilan-progress" aria-hidden="true"><span></span></div>
  <script type="application/json" class="bilan-data">{data}</script>
</dialog>"""


def pistes_block(a):
    n = a["n"]
    f = a["formateur"]
    crit = "".join(f"<li>{esc(c)}</li>" for c in a["criteres"])
    obj = "".join(f"<li>{esc(r)}</li>" for r in f["relances"])
    vig = "".join(f"<li>{esc(v)}</li>" for v in f["vigilance"])
    contenu = (f'<p class="pistes-intro">Ces propositions sont des pistes argumentées, pas un corrigé unique : '
               f'd\'autres réponses sont recevables si elles s\'appuient sur les faits, les textes et le cadre de votre établissement.</p>'
               f'<div class="pistes-attendus">{f["attendus"]}</div>'
               f'<h4>Les objections qu\'on vous opposera, et auxquelles il faut savoir répondre</h4><ul>{obj}</ul>'
               f'<h4>Points de vigilance</h4><ul>{vig}</ul>'
               f'<h4>Votre production est réussie si…</h4><ul class="checks">{crit}</ul>')
    data = chiffrer(contenu)
    return f"""<dialog class="pistes-dlg" aria-label="Propositions de réponse de l'atelier {n}"><section class="pistes" data-pistes>
  <div class="pistes-head"><div><p class="label">Propositions de réponse · protégé</p><h3>Pistes pour l'atelier {n}</h3><p class="muted small">À consulter après votre propre travail : elles servent de référence au bilan et à la relecture.</p></div>
  <div class="pistes-btns"><button class="btn ghost small" type="button" data-pistes-lock hidden>Verrouiller</button><button class="btn small" type="button" data-pistes-close>Fermer</button></div></div>
  <form class="pistes-lock" data-pistes-form action="#" onsubmit="return false">
    <label for="ppwd-{n}" class="sr">Mot de passe</label>
    <div class="lock-row"><input id="ppwd-{n}" type="password" autocomplete="current-password" placeholder="Mot de passe de la formation" required><button class="btn" type="submit">Afficher les propositions</button></div>
    <p class="lock-err" role="alert" hidden>Mot de passe incorrect.</p>
  </form>
  <div class="pistes-body" hidden></div>
  <script type="application/json" class="pistes-data">{data}</script>
</section></dialog>"""


def kit_pages():
    import json, os
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kit_pages.json")
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def kit_box(a, prefix=""):
    n = a["n"]
    pages = kit_pages().get(str(n), {})
    src = f"{prefix}ressources/kits/atelier-{n}-dossier.pdf"
    items = []
    for k, d in enumerate(a["docs"], 1):
        if d.get("type") == "Rebondissement" or d.get("secret"):
            continue
        pg = pages.get(str(k), 1)
        items.append(f'<li><a href="{src}#page={pg}" data-kit-page="{pg}" target="_blank" rel="noopener"><span class="kit-no">{k}</span>{esc(d["titre"])}</a></li>')
    return f"""<details class="kit" data-kit data-src="{src}">
  <summary><span class="kit-ico" aria-hidden="true">PDF</span><span><strong>Le dossier de l'atelier, à l'écran ou sur papier</strong><span class="small muted"> · {len(items)} documents · les mêmes que ceux imprimés sur votre table</span></span></summary>
  <div class="kit-body">
    <ol class="kit-list">{"".join(items)}</ol>
    <div class="kit-view"><iframe title="Dossier imprimable de l'atelier {n}" loading="lazy"></iframe></div>
    <p class="small"><a href="{src}" target="_blank" rel="noopener">Ouvrir le PDF dans un nouvel onglet</a> · <a href="{src}" download>Télécharger</a> · Les rebondissements ne sont pas dans ce dossier : ils apparaissent à l'étape prévue.</p>
  </div>
</details>"""


def competences_list(C, a):
    return '<ul class="comp-list">' + "".join(f'<li><abbr title="{esc(C.C2013[k])}">{k}</abbr><span>{esc(C.C2013[k])}</span></li>' for k in a["competences"]) + "</ul>"


def champ(a, i, cle, label, lignes=4, court=False, classe=""):
    """Champ d'équipe : partagé entre les membres et envoyé au formateur."""
    n, ident = a["n"], "eq-" + cle.replace(":", "-")
    lab = f"Atelier {n} · Étape {i} · {label}"
    if court:
        return f'<textarea id="{ident}" rows="1" data-note="{cle}" data-team data-label="{esc(lab)}" aria-label="{esc(label)}"></textarea>'
    return (f'<div class="team-field {classe}"><label for="{ident}">{esc(label)}</label>'
            f'<textarea id="{ident}" rows="{lignes}" maxlength="6000" data-note="{cle}" data-team data-label="{esc(lab)}"></textarea></div>')


def grille_html(a, i, g):
    n = a["n"]
    pre = "a2:cal" if g["id"] == "cal" else f"a{n}:e{i}:{g['id']}"
    head = "".join(f'<th scope="col">{esc(c)}</th>' for c in g["cols"])
    rows = "".join(
        f'<tr><th scope="row">{esc(r)}</th>' + "".join(
            f'<td data-col="{esc(c)}"><textarea rows="{1 if g.get("court") else 2}" aria-label="{esc(r)} · {esc(c)}" data-note="{pre}:{ri}:{ci}" data-team data-label="Atelier {n} · {esc(g["titre"])} · {esc(r)} · {esc(c)}"></textarea></td>'
            for ci, c in enumerate(g["cols"], 1)) + "</tr>"
        for ri, r in enumerate(g["rows"], 1))
    ctrl = f' data-controle="{g["controle"]}"' if g.get("controle") else (' data-controle="cal"' if g["id"] == "cal" else "")
    note = f'<p class="small muted">{esc(g["note"])}</p>' if g.get("note") else ""
    alerte = '<div class="controle" data-controle-out aria-live="polite" hidden></div>' if ctrl else ""
    return (f'<div class="planner"{ctrl}><p class="label">{esc(g["titre"])}</p><div class="tablewrap"><table class="planner-grid">'
            f'<thead><tr><th></th>{head}</tr></thead><tbody>{rows}</tbody></table></div>{note}{alerte}</div>')


def aide_html(w):
    ai = w.get("aide")
    if not ai:
        return ""
    noms = ("Où chercher", "Comment s'y prendre", "Une amorce à compléter")
    items = "".join(f'<details class="aide-n"><summary><span class="aide-no">{k}</span>{esc(nm)}</summary><p>{esc(x)}</p></details>'
                    for k, (nm, x) in enumerate(zip(noms, ai), 1) if x)
    return f'<div class="aide"><p class="label">Besoin d\'un coup de pouce ?</p><p class="small muted">Cherchez d\'abord sans aide, puis ouvrez-les une par une.</p>{items}</div>'


def travail_html(a, i):
    """Réponses de l'équipe à l'étape i (hors missions, placées dans leurs cartes)."""
    w = a["travail"].get(i)
    if not w:
        return ""
    corps = f'<div class="frise" data-cartes="a{a["n"]}:e{i}:c"></div>' if w.get("cartes") else ""
    if w.get("rappel_cartes"):
        corps += f'<div class="frise" data-cartes="a{a["n"]}:e{w["rappel_cartes"]}:c" data-lecture></div>'
    corps += grille_html(a, i, w["grille"]) if w.get("grille") else ""
    for qi, q in enumerate(w.get("q", []), 1):
        t, l = q if isinstance(q, tuple) else (q, 4)
        corps += champ(a, i, f"a{a['n']}:e{i}:q{qi}", t, l)
    if corps:
        corps = f'<div class="team-work"><p class="team-tag"><span>Notre travail d\'équipe</span> partagé et envoyé au formateur</p>{corps}</div>'
    return corps + aide_html(w)


def retenir_html(a):
    pts = "".join(f"<li><strong>{esc(t)}.</strong> {esc(x)}</li>" for t, x in a["retenir"])
    ver = "".join(f"<li>{esc(x)}</li>" for x in a["verifier"])
    li = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{esc(t)}</a></li>' for t, u in a["liens_retenir"])
    src = f'<h4>Sources</h4><ul class="small">{li}</ul>' if li else ""
    return (f'<details class="retenir"><summary><span class="label">À retenir</span><strong>La fiche de l\'atelier {a["n"]}</strong><span class="small muted">À ouvrir après le bilan du formateur</span></summary>'
            f'<div class="retenir-body"><ul>{pts}</ul><h4>À vérifier dans mon établissement</h4><ul class="checks">{ver}</ul>{src}</div></details>')


def atelier_page(C, a, MALLETTE_BY_ATELIER):
    n = a["n"]
    NB = len(C.ATELIERS)
    docs = a["docs"]
    inl = inline_ids(a)
    sec = secret_ids(a)
    lib_ids = [k for k in range(1, len(docs) + 1) if k not in inl and k not in sec]
    for k in lib_ids:
        assert docs[k - 1].get("groupe"), f"Atelier {n} : document {k} ni affiché ni dans le dossier"
    steps = "".join(f'<li><a href="#a{n}-t{i}" data-step="{i}">{i} · {esc(p["titre"])}</a></li>' for i, p in enumerate(a["phases"], 1))
    steps += f'<li><a href="#a{n}-fin" data-step="fin">Bilan</a></li>'

    sections = []
    for i, p in enumerate(a["phases"], 1):
        parts = []
        if p.get("docs"):
            dc = ((a["travail"].get(i) or {}).get("cartes") or {}).get("doc")   # version papier des cartes : repliée, la frise est plus bas
            parts.append('<div class="docs">' + "".join(doc_card(a, k, docs[k - 1], collapsible=(k == dc)) for k in p["docs"]) + "</div>")
        if p.get("sequence"):
            items = "".join(f'<li class="event" data-event hidden><span class="event-time">{h}</span><p>{esc(x)}</p></li>' for h, x in p["sequence"])
            parts.append(f'<div class="sequence" data-sequence><ol class="events">{items}</ol><button class="btn" type="button" data-next-event>Révéler l\'événement suivant</button><p class="small muted" data-seq-done hidden>Tous les événements sont révélés.</p></div>')
        if p.get("mission"):
            cards = []
            lab = "Volet"
            for gi, g in enumerate(a["groupes"], 1):
                links = "".join(f'<a class="chip-link" href="#a{n}-doc-{k}" data-open-doc>Doc. {k}</a>' for k in g["docs"])
                qs = "".join(f"<li>{esc(q)}</li>" for q in g["questions"])
                rep = ""
                if (a["travail"].get(i) or {}).get("missions"):
                    qui = (f'<label class="qui"><span>Qui s\'en occupe ?</span><select data-qui="a{n}:e{i}:m{gi}w"><option value="">À décider</option><option>Toute l\'équipe</option></select></label>')
                    rep = qui + champ(a, i, f"a{n}:e{i}:m{gi}", "Notre réponse", 6)
                cards.append(f'<article class="mission"><header><span class="mission-no">{lab} {gi}</span><h4>{esc(g["nom"])}</h4><p class="mission-angle">{esc(g["angle"])}</p></header><ol>{qs}</ol><div class="mission-docs"><span class="label">Pistes dans le dossier</span>{links}</div>{rep}</article>')
            mt = esc(p.get("mission_titre", "Les quatre volets de l'enquête"))
            parts.append(f'<div class="missions"><h3 class="label">{mt}</h3><p class="partage"><strong>À vous de choisir.</strong> Partagez-vous les volets, ou traitez-les ensemble. Dans les deux cas, l\'équipe répond aux quatre et chacun doit pouvoir les expliquer.</p><div class="mission-grid">{"".join(cards)}</div><p class="small muted">Les pistes ne suffisent pas : tout le dossier est à votre disposition.</p></div>')
        if p.get("dossier"):
            labf = "Volet"
            filt = '<button type="button" class="filter is-on" data-filter="">Tout le dossier</button>' + "".join(
                f'<button type="button" class="filter" data-filter="{gi}">{labf} {gi} · {esc(g["nom"])}</button>' for gi, g in enumerate(a["groupes"], 1))
            lib = "".join(doc_card(a, k, docs[k - 1], collapsible=True) for k in lib_ids)
            parts.append(f"""<div class="dossier" data-dossier>
  <div class="dossier-head"><h3>Le dossier documentaire</h3><p class="small muted">{len(lib_ids)} documents · ouvrez ceux dont vous avez besoin</p></div>
  <div class="dossier-tools"><div class="filters" role="group" aria-label="Filtrer par volet">{filt}</div>
  <label class="search"><span class="sr">Rechercher dans le dossier</span><input type="search" data-doc-search placeholder="Rechercher un mot…"></label></div>
  <div class="dossier-list">{lib}</div>
  <p class="small muted" data-no-result hidden>Aucun document ne contient ce mot.</p>
</div>""")
        if p.get("affiche"):
            parts.append(f'<div class="affiche"><p class="label">Sur l\'affiche</p><p>{esc(p["affiche"])}</p></div>')
        if p.get("affirmations"):
            aff = "".join(f"<li>{esc(x)}</li>" for x in p["affirmations"])
            parts.append(f'<div class="affirmations"><p class="label">Les affirmations lues par le formateur</p><ol>{aff}</ol><p class="small muted">D\'accord ou pas d\'accord : pas de position médiane.</p></div>')
        if p.get("vote"):
            v = p["vote"]
            opts = "".join(f'<label class="vote-opt"><input type="radio" name="vote-a{n}-{v["id"]}" value="{esc(o)}" data-vote="a{n}:{v["id"]}" data-vote-q="{esc(v["question"])}"><span>{esc(o)}</span></label>' for o in v["options"])
            parts.append(f'<fieldset class="vote"><legend>{esc(v["question"])}</legend><div class="vote-opts">{opts}</div></fieldset>')
        if p.get("rappel_vote"):
            parts.append(f'<div class="recall"><p class="label">Votre premier choix</p><blockquote data-recall-vote="a{n}:{p["rappel_vote"]}"><span class="muted">Aucun vote enregistré sur cet appareil.</span></blockquote></div>')
        if p.get("roles"):
            parts.append(f'<p class="roles"><span class="label">Rôles dans le groupe, à faire tourner à chaque atelier</span>Animateur · gardien du temps · rapporteur · <strong>avocat du diable</strong> : il défend la position inverse de celle du groupe.</p>')
        if p.get("positions"):
            pos = "".join(f'<div class="position pos-{j}"><h4>{esc(t)}</h4><p>{esc(x)}</p></div>' for j, (t, x) in enumerate(p["positions"], 1))
            parts.append(f'<div class="positions">{pos}</div>')
        if p.get("production"):
            crit = "".join(f'<li><label><input type="checkbox" data-check="a{n}:crit:{j}"> {esc(c)}</label></li>' for j, c in enumerate(a["criteres"], 1))
            prol = f'<p class="prolongement"><strong>Pour aller plus loin.</strong> {esc(a["prolongement"])}</p>' if a.get("prolongement") else ""
            parts.append(f'<div class="production-box"><p class="label">Production attendue</p><p class="production">{esc(a["production"])}</p><p class="label">Critères de réussite · cochez quand c\'est vérifié</p><ul class="criteria">{crit}</ul>{prol}</div>')
        if p.get("rappel"):
            parts.append(f'<div class="recall"><p class="label">Ce que vous aviez écrit au début</p><blockquote data-recall="a{n}:t1"><span class="muted">Vous n\'aviez rien noté à l\'étape 1 sur cet appareil.</span></blockquote></div>')
        last = i == len(a["phases"])
        nxt = (f'<button class="btn" type="button" data-next="fin">J\'ai terminé : passer au bilan</button>' if last
               else f'<button class="btn" type="button" data-next="{i + 1}">J\'ai terminé : passer à l\'étape {i + 1}</button>')
        sections.append(f"""<section class="temps" id="a{n}-t{i}" data-temps="{i}"{" hidden" if i > 1 else ""}>
  <header class="temps-head"><span class="temps-no">Étape {i}</span><h2>{esc(p['titre'])}</h2><span class="mod">{esc(p['modalite'])}</span></header>
  {f'<p class="fmt"><span>{esc(p["format"])}</span>{(" " + esc(C.FORMATS[p["format"]])) if p["format"] in C.FORMATS else ""}</p>' if p.get("format") else ""}
  <div class="consigne"><p>{esc(p['consigne'])}</p></div>
  {"".join(parts)}
  {travail_html(a, i)}
  <div class="note-zone"><label for="note-a{n}-t{i}">Mes notes personnelles · étape {i} <span class="prive">jamais envoyées</span></label>
  <textarea id="note-a{n}-t{i}" data-note="a{n}:t{i}" data-label="Atelier {n} · Étape {i} · {esc(p['titre'])}" rows="4" placeholder="Vos réponses, vos arguments, vos doutes. Aucune donnée réelle."></textarea></div>
  <div class="temps-foot">{nxt}</div>
</section>""")

    clot = "".join(f"<li>{esc(q)}</li>" for q in a["cloture"])
    refs = "".join(f'<li><a href="{C.REF[k][1]}" target="_blank" rel="noopener">{esc(C.REF[k][0])}</a></li>' for k in a["refs"])
    ap = f'<a class="btn ghost" href="approfondir/{a["approfondir"]}.html">Approfondir : {esc(C.APPROFONDIR[a["approfondir"]])}</a>' if a.get("approfondir") else ""
    prev_l = f'<a class="btn ghost" href="atelier-{n - 1}.html">← Atelier {n - 1}</a>' if n > 1 else '<a class="btn ghost" href="index.html">← Le parcours</a>'
    next_l = f'<a class="btn" href="atelier-{n + 1}.html">Atelier {n + 1} →</a>' if n < NB else '<a class="btn" href="positionnement.html#fin">Mon positionnement final →</a>'
    pager = "".join(f'<a href="atelier-{k}.html"{ARIA if k == n else ""}>{k}</a>' for k in range(1, NB + 1))
    crit_plain = "".join(f"<li>{esc(c)}</li>" for c in a["criteres"])

    page_html = f"""
<div class="atelier" data-atelier="{n}" data-steps="{len(a['phases'])}">
<section class="hero hero-atelier">
  <div class="wrap">
    <nav class="pager" aria-label="Ateliers">{pager}</nav>
    <p class="eyebrow">Atelier {n} sur {NB} · {esc(a['titre'])} · temps indicatif {fmt_min(duree(C, a))}</p>
    <h1 class="problem">{esc(a['problematique'])}</h1>
    <ul class="moteur" aria-label="Le déroulé de l'atelier">{"".join(f"<li>{esc(m)}</li>" for m in a.get("moteur", []))}</ul>
  </div>
</section>
<div class="wrap">
  <section class="situation" aria-labelledby="sit-{n}">
    <p class="label" id="sit-{n}">La situation</p>
    <div class="situation-txt">{a['situation'].strip()}</div>
  </section>
  <section class="equipe" data-equipe aria-label="Notre équipe"></section>
  {kit_box(a)}

  <section class="brief">
    <div class="brief-col"><h2 class="label">Ce que l'atelier vous fait travailler</h2><ul class="checks">{"".join(f"<li>{esc(o)}</li>" for o in a['objectifs'])}</ul></div>
    <div class="brief-col"><h2 class="label">Compétences du CPE</h2>{competences_list(C, a)}
      <p class="small muted">Référentiel de formation 2026 : {esc(a['blocs_detail'])}.</p>
      <h2 class="label">Vous devrez produire</h2><p class="production">{esc(a['production'])}</p>{f'<p class="small muted">Pour aller plus loin : {esc(a["prolongement"])}</p>' if a.get("prolongement") else ""}
      <details class="crit-preview"><summary>Voir les critères de réussite</summary><ul>{crit_plain}</ul></details></div>
  </section>

  <section class="howto">
    <p><strong>Comment avancer ?</strong> Cet atelier a son propre déroulé : {esc(", ".join(a.get("moteur", [])).lower())}. Chaque étape ne s'ouvre que lorsque la précédente est terminée. {"Dans le dossier, tout n&#39;est pas fiable, et une information nouvelle viendra bousculer vos conclusions. " if n == 1 else ""}Les mots soulignés en pointillé sont expliqués au survol ou au toucher, et dans le <a href="lexique.html">lexique</a>.</p>
    <div class="howto-actions"><button class="btn ghost small" type="button" data-reset>Recommencer l'atelier</button><button class="btn ghost small" type="button" data-print-revealed>Imprimer les documents ouverts</button><button class="btn ghost small" type="button" data-open-bilan>Bilan formateur 🔒</button><button class="btn ghost small" type="button" data-open-pistes>Propositions de réponse 🔒</button></div>
  </section>

  <ol class="stepper" aria-label="Étapes de l'atelier">{steps}</ol>
  {"".join(sections)}

  <section class="temps cloture" id="a{n}-fin" data-temps="fin" hidden>
    <header class="temps-head"><span class="temps-no">Bilan</span><h2>Mise en commun et apports</h2><span class="mod">Collectif · {C.BILAN_MIN} min</span></header>
    <section class="rendre" data-rendre aria-label="Envoyer notre travail"></section>
    <div class="bilan-launch">
      <div><p class="label">Diaporama du formateur · protégé</p><p>Bilan dialogué : les équipes répondent d'abord, puis le formateur fait les apports, avec trois questions à la salle.</p></div>
      <button class="btn big" type="button" data-open-bilan>Ouvrir le bilan ▸</button>
    </div>
    <h3 class="label">Pour conclure, chacun pour soi</h3>
    <ol class="questions">{clot}</ol>
    <div class="note-zone"><label for="note-a{n}-fin">Ce que je retiens de l'atelier {n} <span class="prive">jamais envoyé</span></label>
    <textarea id="note-a{n}-fin" data-note="a{n}:fin" data-label="Atelier {n} · Ce que je retiens" rows="5" placeholder="Le geste professionnel que je garde, l'idée qui m'a déplacé, ce que je vérifierai dans mon établissement."></textarea></div>
    <div class="pistes-launch"><div><p class="label">Propositions de réponse · protégé</p><p>Les pistes argumentées pour chaque étape, à relire après votre travail.</p></div><button class="btn" type="button" data-open-pistes>Voir les propositions de réponse 🔒</button></div>
    {retenir_html(a)}
    <div class="refs"><h3 class="label">Textes de référence</h3><ul>{refs}</ul></div>
    <div class="actions">{ap}<a class="btn ghost" href="mallette.html#fiche-{MALLETTE_BY_ATELIER.get(n, 1)}">Compléter ma fiche de mallette</a></div>
  </section>
  <nav class="next-prev" aria-label="Atelier précédent et suivant">{prev_l}{next_l}</nav>
</div>
</div>
@@DIALOGS@@
<noscript><style>.temps[hidden],.event[hidden]{{display:block!important}}</style></noscript>
"""
    return lexify(C, page_html).replace("@@DIALOGS@@", bilan_dialog(a) + "\n" + pistes_block(a))


def formateur_page(C, a):
    n = a["n"]
    NB = len(C.ATELIERS)
    f = a["formateur"]
    total = duree(C, a)
    rows = "".join(
        f"<tr><td><strong>{i}. {esc(p['titre'])}</strong><br><span class=\"small muted\">{esc(p.get('format', ''))}</span></td><td>{p['duree']} min</td><td>{esc(p['modalite'])}</td><td>{esc(f['deroule'][i - 1])}</td></tr>"
        for i, p in enumerate(a["phases"], 1))
    rows += f"<tr><td><strong>Bilan</strong></td><td>{C.BILAN_MIN} min</td><td>Collectif</td><td>Bilan dialogué : 5 minutes de retour des équipes sur la diapositive « À vous d'abord », puis {C.BILAN_MIN - 5} minutes d'apports ponctuées de trois questions à la salle.</td></tr>"
    pieges = []
    for k, d in enumerate(a["docs"], 1):
        if d.get("type") == "Rebondissement":
            pieges.append(f"<li>Document {k} · {esc(d['titre'])} : rebondissement, à révéler au temps prévu.</li>")
        elif d.get("secret"):
            pieges.append(f"<li>Document {k} · {esc(d['titre'])} : cartes à découper et à remettre aux seuls joueurs concernés. Ce document n'apparaît pas sur la page stagiaire.</li>")
    groupes = "".join(
        f'<tr><td>{gi} · {esc(g["nom"])}</td><td>{esc(g["angle"])}</td><td>{", ".join(str(x) for x in g["docs"])}</td></tr>'
        for gi, g in enumerate(a["groupes"], 1))
    groupes = f'<section class="block"><h2>Les volets de l\'enquête</h2><div class="tablewrap"><table><thead><tr><th>Volet</th><th>Question</th><th>Documents pistes</th></tr></thead><tbody>{groupes}</tbody></table></div></section>' if groupes else ""
    seq = ""
    for p in a["phases"]:
        if p.get("sequence"):
            seq = '<h3>Événements à révéler</h3><ol class="events plain">' + "".join(f'<li class="event"><span class="event-time">{h}</span><p>{esc(x)}</p></li>' for h, x in p["sequence"]) + "</ol>"
    docs = "".join(doc_card(a, k, d) for k, d in enumerate(a["docs"], 1))
    pager = "".join(f'<a href="atelier-{k}.html"{ARIA if k == n else ""}>{k}</a>' for k in range(1, NB + 1))
    outline = "".join(f"<li>{esc(s.get('titre') or s.get('texte', ''))}</li>" for s in a["slides"])
    prol = f'<p class="small muted">Pour aller plus loin : {esc(a["prolongement"])}</p>' if a.get("prolongement") else ""
    protege = f"""
  <section class="brief">
    <div class="brief-col"><h2 class="label">Objectifs</h2><ul class="checks">{"".join(f"<li>{esc(o)}</li>" for o in a['objectifs'])}</ul>
      <h2 class="label">Production</h2><p class="production">{esc(a['production'])}</p>{prol}</div>
    <div class="brief-col"><h2 class="label">Compétences (arrêté 2013)</h2>{competences_list(C, a)}
      <p class="small muted">Référentiel de formation 2026 : {esc(a['blocs_detail'])}.</p>
      <h2 class="label">Matériel</h2><ul>{"".join(f"<li>{esc(m)}</li>" for m in f['materiel'])}</ul></div>
  </section>
  <section class="block"><h2>Déroulé</h2><div class="tablewrap"><table class="deroule"><thead><tr><th>Étape</th><th>Durée</th><th>Modalité</th><th>Conduite du formateur</th></tr></thead><tbody>{rows}</tbody><tfoot><tr><td>Total indicatif</td><td>{fmt_min(total)}</td><td colspan="2"></td></tr></tfoot></table></div>
  <ul class="small muted">{"".join(pieges)}</ul></section>
  {groupes}
  <section class="block relances"><h2>Questions pour mettre en difficulté</h2><p class="muted">À poser en circulant, sans donner la réponse. Le but est que le stagiaire argumente avec le dossier.</p><ul>{"".join(f"<li>{esc(r)}</li>" for r in f['relances'])}</ul></section>
  <section class="block corrige"><h2>Ce que l'on attend</h2>{f['attendus']}{seq}</section>
  <section class="block vigilance"><h2>Points de vigilance</h2><ul>{"".join(f"<li>{esc(v)}</li>" for v in f['vigilance'])}</ul></section>
  <section class="block"><h2>Le diaporama de bilan</h2><p class="muted">{len(a['slides'])} diapositives. Il s'ouvre avec le bouton « Projeter le bilan », en haut de cette page, ou depuis la fin de la page stagiaire.</p><ol>{outline}</ol></section>
  <section class="block"><h2>Le dossier complet (version imprimable)</h2>
  <p><a class="btn" href="../ressources/kits/atelier-{n}-complet.pdf" target="_blank" rel="noopener">PDF à imprimer pour la salle, rebondissements et cartes compris</a> <a class="btn ghost" href="../ressources/kits/atelier-{n}-dossier.pdf" target="_blank" rel="noopener">PDF vu par les stagiaires</a></p>
  <p class="small muted">Le PDF complet est protégé par le mot de passe de la formation. Un document par page, pour l'imprimer en cartes-documents à poser sur les tables. Sur la page stagiaire, les documents de départ et les rebondissements n'apparaissent qu'à l'étape prévue, et les cartes secrètes n'apparaissent pas.</p><div class="docs all">{docs}</div></section>"""
    data = chiffrer(protege)
    return f"""
<section class="hero hero-formateur">
  <div class="wrap">
    <nav class="pager" aria-label="Fiches formateur">{pager}</nav>
    <p class="eyebrow">Fiche formateur · Atelier {n} · temps indicatif {fmt_min(total)}</p>
    <h1>{esc(a['titre'])}</h1>
    <p class="lead">{esc(a['problematique'])}</p>
    <ul class="moteur">{"".join(f"<li>{esc(m)}</li>" for m in a.get("moteur", []))}</ul>
    <div class="hero-actions"><button class="btn light" type="button" data-open-bilan>Projeter le bilan</button><a class="btn light ghost" href="../atelier-{n}.html">Page stagiaire</a><button class="btn light ghost" type="button" data-print-page>Imprimer la fiche</button></div>
  </div>
</section>
<div class="wrap">
<section class="pistes pistes-inline" data-pistes>
  <div class="pistes-head"><div><p class="label">Fiche formateur · protégée</p><h2>Déroulé, corrigés et dossier complet</h2><p class="muted small">Saisissez le mot de passe de la formation. Il reste mémorisé sur cet appareil jusqu'à ce que vous cliquiez sur « Verrouiller ».</p></div>
  <div class="pistes-btns"><button class="btn ghost small" type="button" data-pistes-lock hidden>Verrouiller</button></div></div>
  <form class="pistes-lock" data-pistes-form action="#" onsubmit="return false">
    <label for="fpwd-{n}" class="sr">Mot de passe</label>
    <div class="lock-row"><input id="fpwd-{n}" type="password" autocomplete="current-password" placeholder="Mot de passe de la formation" required><button class="btn" type="submit">Afficher la fiche</button></div>
    <p class="lock-err" role="alert" hidden>Mot de passe incorrect.</p>
  </form>
  <div class="pistes-body" hidden></div>
  <script type="application/json" class="pistes-data">{data}</script>
</section>
</div>
{bilan_dialog(a)}
"""
