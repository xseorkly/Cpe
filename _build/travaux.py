# -*- coding: utf-8 -*-
"""Travail d'équipe en ligne : questions à rendre, aides, apports à retenir.

Pour chaque atelier (clé = titre) :
- etapes : numéro d'étape -> dict
    cartes  : cartes à placer sur une frise (document source, cases, hésitation possible)
    q       : questions auxquelles l'équipe répond (texte ou (texte, lignes))
    missions: True si l'équipe traite les volets du dossier (une réponse par volet, répartition libre)
    grille  : tableau à remplir (id, titre, colonnes, lignes, sens de lecture du PDF)
    aide    : trois coups de pouce (où chercher, comment faire, une amorce)
  Une étape absente de ce dictionnaire est personnelle : rien n'est envoyé.
- retenir  : fiche « À retenir », ouverte aux stagiaires après le bilan
- verifier : ce que chacun vérifie dans son établissement
- slides   : apports institutionnels ajoutés au diaporama de bilan
"""

MOIS = ["Septembre", "Octobre", "Novembre", "Décembre", "Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Toute l'année"]
DOMAINES = ["Démocratie scolaire", "Équipe AED", "Suivi des élèves", "Prévention et pilotage"]
INST = "https://www.aefe.gouv.fr/sites/default/files/asset/file/2022-06-21-circulaire-aefe-instances-etablissements.pdf"
CONTRA = "https://eduscol.education.gouv.fr/sites/default/files/document/sanctions-punitions-fiche-contradictoire-130524.pdf"
DISC = "https://eduscol.education.gouv.fr/5043/les-procedures-disciplinaires"
PHONE = "https://www.education.gouv.fr/interdiction-du-telephone-portable-dans-les-ecoles-et-les-colleges-et-pause-numerique-7334"

T = {}

T["Découvrir mon métier de CPE"] = dict(
    etapes={
        2: dict(missions=True,
                q=["Les douze messages, rangés sous quatre verbes : je décide, je conseille, je coopère, je signale.",
                   "Les lignes de la fiche de poste à faire réviser, et la raison."],
                aide=("Regardez d'abord la date et l'auteur de chaque texte (documents 3, 4 et 10). Comparez ensuite la fiche de poste (6) au tableau « Qui décide quoi » (7).",
                      "Posez les mêmes quatre questions à chaque document : qui l'écrit ? quand ? pour qui ? qu'est-ce qui l'annule ou le limite ?",
                      "« Cette ligne me confie… Or le document n° … réserve cette décision à… Je propose d'écrire plutôt… »")),
        3: dict(q=["Faut-il répondre à M. Garnier ? Quand, et par quel canal ?", "La première phrase que vous lui dites, mot pour mot."],
                aide=("Relisez le document 9 en séparant deux choses : le canal utilisé et le reproche de fond.",
                      "Une bonne première phrase n'accuse pas, ne s'excuse pas et propose un moment pour se parler.",
                      "« J'ai lu votre message. J'aimerais que nous en parlions tous les deux avant jeudi, parce que… »")),
        4: dict(q=[("Le texte de votre intervention de trois minutes.", 12)],
                aide=("Reprenez votre tri des messages : chaque verbe peut vous donner un exemple concret.",
                      "Trois minutes, c'est environ 400 mots. Prévoyez quatre temps : qui je suis, ce que je fais, ce qui ne relève pas de moi, mes deux priorités.",
                      "« Mon rôle, dans cet établissement, c'est d'abord… Vous pourrez compter sur moi pour… Je ne déciderai pas de…, mais je… »")),
    },
    retenir=[
        ("Mes missions", "La circulaire de 2015 fixe trois domaines : la politique éducative, le suivi des élèves, l'organisation de la vie scolaire. Elle s'applique aux CPE titulaires et sert de référence aux autres."),
        ("Quatre verbes", "Je décide, je conseille, je coopère, je signale. Une demande se range toujours sous l'un des quatre."),
        ("Trois statuts d'établissement", "Dans le réseau, un établissement est en gestion directe, conventionné ou partenaire. Ce statut change l'employeur, le droit applicable et les voies de recours."),
        ("L'identité professionnelle", "Pour Claude Dubar, elle se construit entre l'image que j'ai de mon métier et celle que les autres m'attribuent."),
        ("L'actualité du téléphone", "En France, l'interdiction du téléphone est étendue aux lycées depuis la rentrée 2026. Le règlement intérieur en fixe les modalités et les exceptions."),
    ],
    verifier=["Le statut de mon établissement et mon type de contrat", "Ma fiche de poste et la personne qui peut la réviser", "La règle locale sur le téléphone au collège et au lycée"],
    liens=[("Ministère : interdiction du téléphone portable, de l'école au lycée", PHONE)],
    slides=[dict(t="etapes", titre="Trois statuts d'établissement dans le réseau AEFE", etapes=[("Gestion directe", "L'AEFE gère l'établissement ; recours possible devant le tribunal administratif de Paris"), ("Conventionné", "Un organisme gestionnaire, lié à l'AEFE par une convention"), ("Partenaire", "Un organisme gestionnaire autonome ; l'homologation engage sur le cadre français")], source="Circulaire AEFE n° 0732 du 21 juin 2022 ; à vérifier avec votre direction")],
)

T["Construire mon année de CPE"] = dict(
    etapes={
        1: dict(cartes=dict(doc=8, titre="Notre frise de l'année", deck="Les douze cartes « moments forts »", cases=MOIS, hesite=True,
                            note="Placez chaque carte au mois où le moment commence. « Toute l'année » : seulement s'il ne s'arrête jamais."),
                q=["Les trois cartes sur lesquelles l'équipe a hésité, et pourquoi."],
                aide=("Cherchez les cartes qui dépendent d'une autre : on ne forme pas des délégués qui ne sont pas élus.",
                      "Placez d'abord ce qui a une date imposée, puis ce qui doit venir avant.", None)),
        2: dict(missions=True, rappel_cartes=1,
                grille=dict(id="cal", titre="Notre calendrier annuel", cols=DOMAINES, rows=MOIS, sens="col",
                            note="Pour chaque moment : quoi, qui pilote, avec qui, date au plus tard."),
                aide=("Croisez toujours deux documents : les repères nationaux (3) et le calendrier du lycée Horizon (4).",
                      "Partez de la fin. Quelle est la date du premier conseil d'établissement ? Qui doit y siéger ? Que faut-il avoir fait avant ?",
                      "Un exemple de case : « Élection des délégués · CPE avec les professeurs principaux · au plus tard le… »")),
        3: dict(q=["Un oubli, une collision de dates et une bonne idée relevés par les autres équipes.", "Ce que vous changez dans votre calendrier après leur passage."],
                aide=("Regardez surtout les semaines où deux lignes se remplissent en même temps.", "Une collision, c'est une même personne attendue à deux endroits, ou une étape placée après celle qu'elle prépare.", None)),
        4: dict(q=["Ce que nous déplaçons, et à quelle date.", "Ce que nous maintenons coûte que coûte, et pourquoi.", "Ce que nous préparons pour la visite de l'inspecteur."],
                aide=("Prenez les trois nouvelles du document 10 une par une et suivez leurs conséquences dans chaque ligne.",
                      "Deux colonnes suffisent : ce qui bouge, ce qui ne bouge pas. Pour chaque ligne, dites qui il faut prévenir.",
                      "« Le conseil d'établissement passe au 23 novembre. Cela nous permet de… mais nous oblige à… »")),
        5: dict(q=[("Au moins trois périodes de vigilance de l'année, chacune avec votre arbitrage.", 6), ("La page que vous remettez à la proviseure : l'essentiel en dix lignes.", 10)],
                aide=("Vos périodes chargées sont déjà dans le calendrier : cherchez les mois où les cases débordent.",
                      "Un arbitrage dit ce que l'on fait, ce que l'on reporte et qui en décide.",
                      "« Du … au …, trois chantiers se superposent : … Nous proposons de reporter… et de confier… à… »")),
    },
    retenir=[
        ("Planifier à rebours", "On part de la date imposée et on remonte : premier conseil, élus formés, élections, campagne, information des classes."),
        ("Les élections", "La circulaire AEFE sur les instances place les élections avant la fin de la septième semaine de l'année scolaire."),
        ("Le CVL", "Il est présidé par le chef d'établissement. Dix lycéens y sont élus pour deux ans, et la moitié des sièges est renouvelée chaque année."),
        ("Le CVC", "Ses membres sont élus ou désignés au plus tard à la fin de l'année civile."),
        ("Le cycle des AED", "Le recrutement se prépare au printemps précédent. Accueil, entretien intermédiaire et bilan se posent dans l'agenda dès la rentrée."),
    ],
    verifier=["La date du premier conseil d'établissement", "Le calendrier des jours fériés du pays d'accueil", "Le type et la durée des contrats de mes AED"],
    liens=[("AEFE : circulaire sur les instances, 21 juin 2022 (PDF)", INST)],
    slides=[dict(t="points", titre="Ce que fixe la circulaire AEFE sur les instances", points=["Des élections avant la fin de la septième semaine", "Un CVL de dix lycéens élus pour deux ans, renouvelés par moitié chaque année", "Un CVC constitué au plus tard à la fin de l'année civile", "Une information sur le rôle des délégués avant leur élection"], source="Circulaire AEFE n° 0732 du 21 juin 2022")],
)

T["Animer et accompagner l'équipe AED"] = dict(
    etapes={
        2: dict(missions=True,
                aide=("Sur le cadre, comparez le type de contrat d'Elsa (4) et le public visé par la circulaire (3). Sur les écrits, lisez les documents 6 et 7 ensemble.",
                      "Pour chaque volet, écrivez trois lignes : ce que l'on sait, ce qui pose problème, ce que nous proposons.",
                      "« Ce document concerne les AED qui… Or Elsa… Donc la réponse doit venir de… »")),
        3: dict(q=["Une réplique qui a ouvert l'échange avec Antoine, une réplique qui l'a fermé."],
                aide=("Appuyez-vous sur la fiche DESC (document 13).",
                      "DESC : je Décris les faits, j'Exprime leur effet, je Suggère une solution, je Conclus par un accord.",
                      "« Mardi, devant l'équipe, tu as dit… Cela me met en difficulté parce que… Je te propose… »")),
        4: dict(q=["Première décision obtenue : quoi, qui, pour quand ?", "Deuxième décision obtenue : quoi, qui, pour quand ?", "Ce que les observateurs ont remarqué dans la conduite de la réunion."],
                aide=("Le compte rendu de mars (document 9) montre ce qui manque à une réunion sans décision.",
                      "Annoncez au début les deux décisions attendues, puis reformulez chacune avant de passer à la suite.",
                      "« Si je résume, à partir de lundi, … fera… et nous vérifierons le… »")),
        5: dict(q=["À propos de l'élève et de sa famille : ce que nous répondons.", "À propos de l'équipe : ce que nous faisons.", "À la direction : ce que nous lui disons et lui demandons."],
                aide=("Relisez le document 11, puis ce que vous aviez trouvé dans le volet « Les écrits ».",
                      "Dites ce que vous saviez, depuis quand, et ce que vous avez fait. Ne minimisez pas.",
                      "« J'ai appris l'existence de ce groupe le… J'aurais dû… Voici ce que je propose dès aujourd'hui : … »")),
        6: dict(q=[("La charte de transmissions : au moins cinq règles vérifiables, et la date du bilan.", 10)],
                aide=("Reprenez une règle par volet : le cadre, les écrits, les personnes, la réunion.",
                      "Une règle vérifiable répond à cinq questions : qui, fait quoi, avec quel outil, avant quand, contrôlé comment ?",
                      "« Avant de quitter son poste, chaque AED écrit dans le cahier… Le CPE le lit chaque jour à… »")),
    },
    retenir=[
        ("Deux autorités à distinguer", "Le chef d'établissement ou l'employeur a l'autorité hiérarchique. Le CPE coordonne, organise et accompagne."),
        ("DESC", "Décrire les faits, exprimer leur effet, suggérer une solution, conclure par un accord. En tête-à-tête, jamais devant l'équipe."),
        ("Une réunion qui décide", "Un ordre du jour court, une décision, un responsable, une date et un compte rendu lu par tous."),
        ("Le devoir de discrétion", "Les informations sur les élèves ne circulent que par les outils de l'établissement, et seulement vers ceux qui en ont besoin."),
        ("Après une fuite de données", "Prévenir la direction tout de suite, conserver la preuve, ne rien effacer seul. Là où le RGPD s'applique, l'établissement dispose de 72 heures pour notifier l'autorité, sauf risque improbable."),
    ],
    verifier=["Le droit du travail applicable à mes AED", "Les outils numériques autorisés pour les transmissions", "La personne chargée de la protection des données"],
    liens=[("CNIL : les violations de données personnelles", "https://www.cnil.fr/fr/notifier-une-violation-de-donnees-personnelles")],
    slides=[dict(t="etapes", titre="Une fuite de données d'élèves : que faire ?", etapes=[("Prévenir", "La direction, tout de suite"), ("Conserver", "Une preuve datée, sans la diffuser"), ("Arrêter", "L'usage de l'outil en cause pour le service"), ("Évaluer", "Direction et délégué à la protection des données : notification sous 72 h là où le RGPD s'applique"), ("Reprendre", "La règle avec l'équipe, sans désigner un coupable en public")], source="RGPD, article 33 ; hors de l'Union européenne, droit local")],
)

T["Organiser et piloter la vie scolaire"] = dict(
    etapes={
        2: dict(missions=True,
                q=[("Le mur des preuves : chaque piège trouvé, avec le calcul ou le document qui le démontre.", 8)],
                aide=("Mettez côte à côte le tableau de chiffres (3), le calendrier (4) et la note du référent numérique (5).",
                      "Avant de comparer deux semaines, demandez-vous par quoi il faut diviser, et si toutes les données ont été saisies.",
                      "« En semaine 1 : … retards ÷ … jours = … par jour. En semaine 3 : … Donc on peut dire que… mais pas que… »")),
        3: dict(grille=dict(id="plan", titre="Le planning de lundi", cols=["Portail", "Cour", "Étude", "Cantine", "Accueil"], rows=["T1 · 08:00", "T2 · 10:00", "T3 · 12:00", "T4 · 13:15"], sens="row", court=True, controle="aed",
                            note="Écrivez les prénoms. Un poste fermé : écrivez « fermé ». Le contrôle signale les règles non respectées, sans donner la solution."),
                q=["Postes à tenir, postes possibles : votre décompte.", "Votre arbitrage, et une action qui ne dépend pas des AED."],
                aide=("Toutes les règles sont dans le document 8. Relisez la particularité de Bérénice et celle du portail du matin.",
                      "Commencez par les créneaux où le moins d'AED sont disponibles, puis comptez les postes de chacun.",
                      "« Il faut … postes, nous en avons au plus … Nous choisissons de… parce que… »")),
        4: dict(q=["Le planning recomposé : ce qui est maintenu, ce qui est fermé.", "Le message envoyé à l'équipe."],
                aide=("Deux contraintes s'ajoutent : une absence et un exercice à 13 h 20.",
                      "Protégez d'abord la sécurité des élèves, puis l'étude, puis le reste. Dites clairement ce qui est fermé.",
                      "« Bonjour à tous. David est absent. Voici ce qui change ce matin : … Merci de me confirmer… »")),
        5: dict(q=[("La note d'une page à la proviseure.", 12), "La meilleure réponse entendue face aux objections de M. Vidal."],
                aide=("Votre mur des preuves contient déjà les constats et leurs sources.",
                      "Cinq parties courtes : le constat, la preuve, la limite des données, l'action, l'indicateur et sa date.",
                      "« Les retards n'ont pas baissé de façon démontrée : … La cause principale est… Je propose… »")),
    },
    retenir=[
        ("Lire un chiffre", "Avant de comparer : même durée, même périmètre, même façon de compter. Sinon, on le dit."),
        ("Trianguler", "Un diagnostic solide croise des chiffres, une observation et des paroles."),
        ("Le climat scolaire", "Il se mesure et se pilote. L'AEFE a annoncé l'ouverture à son réseau des enquêtes locales de climat scolaire en 2024 : demandez à votre zone comment y accéder."),
        ("Arbitrer", "Quand tout ne tient pas, on ferme un poste en le disant. On ne fait jamais tenir deux postes à la même personne."),
        ("Rendre compte", "Un fait, une preuve, une limite, une proposition, un indicateur et une date."),
    ],
    verifier=["Comment les retards sont saisis, et par qui", "Les horaires des cars et l'ouverture des accès", "L'accès aux enquêtes de climat scolaire dans ma zone"],
    liens=[("Assemblée nationale : réponse sur pHARe et les enquêtes de climat scolaire dans le réseau AEFE (2023)", "https://www.assemblee-nationale.fr/dyn/16/questions/QANR5L16QE9893.pdf")],
    slides=[dict(t="points", titre="Mesurer le climat scolaire dans le réseau AEFE", points=["Les enquêtes locales de climat scolaire aident l'établissement à poser son propre diagnostic", "L'AEFE en a annoncé l'ouverture à son réseau à partir de janvier 2024", "Des formateurs de zone peuvent accompagner les établissements", "Modalités actuelles : à demander à votre zone"], source="Réponse ministérielle, JO du 29 août 2023")],
)

T["Comprendre les adolescents"] = dict(
    etapes={
        2: dict(missions=True,
                q=["Ce qui contredit chacun des quatre regards, et qu'il faut dire honnêtement."],
                aide=("Partez toujours des fiches d'incident (2) et du relevé (3) : ce sont les seuls faits datés.",
                      "Triez en trois colonnes. Fait : on peut le filmer. Interprétation : on l'explique. Jugement : on qualifie la personne.",
                      "Exemple : « insolent » est un jugement ; « a dit “ça sert à rien” et a posé son stylo » est un fait.")),
        3: dict(q=["Trois faits sur lesquels toute la salle est d'accord.", "Deux hypothèses, sans choisir.", "Les informations qui manquent, et la personne qui peut les donner."],
                aide=("Cherchez ce qui revient chez plusieurs adultes : l'heure, le lieu, la matière, la consigne.",
                      "Une hypothèse utile peut être vérifiée. Écrivez à côté comment vous le feriez.",
                      "« Nous observons que… Cela pourrait s'expliquer par… ou par… Pour le savoir, il faudrait… »")),
        4: dict(q=["Que faites-vous du compte rendu de la psychologue ?", "À qui transmettez-vous quoi, et sous quelle forme ?"],
                aide=("Le document 11 distingue secret professionnel, secret partagé et aménagements.",
                      "Demandez-vous de quoi chaque adulte a besoin pour agir en classe. Il a rarement besoin du document lui-même.",
                      "« Avec l'accord de la mère, je transmets à… uniquement… Le document, lui, est remis à… »")),
        5: dict(grille=dict(id="obs", titre="La grille d'observation, complétée", cols=["Votre choix"], rows=["Qui observe", "Sur quels créneaux", "Un exemple de fait à noter", "À qui et quand la grille est remise", "Date du bilan avec l'équipe"], sens="row"),
                q=[("Votre réponse écrite à Mme Roche.", 12)],
                aide=("Relisez la demande de Mme Roche (document 1) : que veut-elle vraiment pouvoir faire ?",
                      "Quatre temps : reconnaître sa difficulté, décrire les faits, proposer un appui concret, fixer une date.",
                      "« Vous me dites que… et je comprends que… Ce que nous avons observé : … Je vous propose, dès… »")),
    },
    retenir=[
        ("Décrire avant d'expliquer", "Plus on monte dans l'interprétation, plus on parle de soi et moins on parle de l'élève."),
        ("L'étiquetage", "Pour Howard Becker, une étiquette finit par orienter le regard de tous, et parfois la conduite de celui qui la porte."),
        ("L'effet des attentes", "Robert Rosenthal et Lenore Jacobson ont montré en 1968 que les attentes des adultes peuvent influencer les élèves. L'ampleur de cet effet reste discutée."),
        ("Pas de diagnostic", "Le CPE décrit, alerte et oriente. Le diagnostic appartient aux professionnels de santé."),
        ("Partager juste ce qu'il faut", "On transmet un besoin et une façon d'aider, pas un document de santé."),
    ],
    verifier=["Les aménagements possibles et la personne qui les instruit", "Les professionnels de santé présents ou partenaires", "Les ressources AEFE sur l'école inclusive"],
    liens=[],
    slides=[dict(t="def", titre="Le pouvoir des étiquettes", terme="L'étiquetage et l'effet des attentes", definition="Pour le sociologue Howard Becker, une étiquette oriente le regard de tous sur celui qui la porte. Rosenthal et Jacobson ont montré que les attentes des adultes peuvent aussi influencer les élèves ; l'ampleur de cet effet est discutée. Décoller une étiquette, c'est rouvrir des possibles.", source="Becker, Outsiders, 1963 ; Rosenthal et Jacobson, Pygmalion in the Classroom, 1968")],
)

T["Accompagner un élève et sa famille"] = dict(
    etapes={
        2: dict(missions=True,
                aide=("Placez le relevé (1) à côté de la garde alternée : regardez semaine par semaine.",
                      "À chaque pièce, écrivez ce qu'elle apporte, ce qu'elle n'explique pas, puis déplacez votre curseur.",
                      "« Cette pièce explique… mais pas… Notre curseur passe de … à … parce que… »")),
        3: dict(q=["La question ou l'attitude qui a ouvert la parole de Mila, celle qui l'a fermée.", "Face au père : la phrase qui a permis d'avancer."],
                aide=("La fiche méthode (document 8) donne l'ordre de l'entretien.",
                      "Préférez « Comment se passe ton matin ? » à « Pourquoi es-tu en retard ? ». Laissez des silences.",
                      "« Je ne peux pas te promettre de tout garder pour moi. Si tu es en danger, j'en parlerai, et je te dirai à qui. »")),
        4: dict(q=["Accompagner ou alerter ? Votre choix, justifié par des faits.", "Ce que vous répondez à Mila, mot pour mot.", "Qui associez-vous, dans quel ordre ? Que deviennent les retenues ?"],
                aide=("Relevez dans le document 10 ce qui est certain : qui, quand, combien de temps, avec quel effet.",
                      "Trois questions : y a-t-il un danger maintenant ? la situation peut-elle s'aggraver vite ? un adulte peut-il agir dès ce soir ? Au moindre doute, on alerte.",
                      "« Nous choisissons de… parce que… Si … se produit, nous passons immédiatement à… »")),
        5: dict(q=[("Le compte rendu de l'entretien : date, personnes, faits, paroles entre guillemets, décisions.", 8), ("Le plan de suivi de Mila : actions, responsables, dates, information des deux parents.", 10)],
                aide=("Reprenez vos réponses à l'étape précédente : elles contiennent déjà les décisions.",
                      "Relisez chaque ligne du compte rendu : est-ce vu, entendu ou supposé ? Barrez ce qui est supposé.",
                      "« Action : … Responsable : … Échéance : … Nous saurons que cela marche si… »")),
    },
    retenir=[
        ("Les signaux faibles", "Un signe isolé ne dit rien. C'est leur rencontre dans le temps qui alerte."),
        ("Annoncer le cadre", "On prévient l'élève avant qu'il parle : on ne promet pas le secret."),
        ("Deux parents", "Sauf décision de justice, les deux parents sont informés de la même façon. Dans le pays d'accueil, vérifiez le droit de la famille applicable."),
        ("Accompagner ou alerter", "Une difficulté se travaille avec la famille. Un danger, ou un risque de danger, part sans délai vers la direction."),
        ("Prévenir le décrochage", "En France, un groupe de prévention du décrochage réunit direction, CPE, santé et référent. Votre établissement peut avoir un équivalent."),
    ],
    verifier=["La procédure locale en cas d'absences répétées", "Le service social ou son équivalent local", "L'instance qui suit les élèves en difficulté"],
    liens=[("IH2EF : prévention et lutte contre le décrochage scolaire", "https://www.ih2ef.gouv.fr/en/node/1019/pdf")],
    slides=[dict(t="points", titre="Ne pas rester seul : le suivi à plusieurs", points=["En France, le groupe de prévention du décrochage réunit direction, CPE, santé et référent décrochage", "Dans le réseau : cellule de suivi ou de veille, selon l'établissement", "Une situation, un pilote, une date de réévaluation", "On partage ce qui est utile pour agir, rien de plus"], source="IH2EF, prévention et lutte contre le décrochage scolaire")],
)

T["Gérer un incident et protéger les élèves"] = dict(
    etapes={
        1: dict(cartes=dict(doc=11, titre="Notre première heure", deck="Les douze cartes", hesite=True,
                            cases=["8 h 05", "8 h 15", "8 h 25", "8 h 35", "8 h 45", "8 h 55", "À ne jamais faire"],
                            note="Placez chaque carte à l'heure où vous commencez l'action."),
                q=["Pourquoi commencer par ces cartes ?", "Les cartes que vous ne feriez jamais : expliquez."],
                aide=("Séparez les cartes en trois tas : protéger, établir les faits, communiquer.",
                      "Demandez-vous, pour chaque carte : que se passe-t-il si je la fais trop tard ?", None)),
        2: dict(missions=True,
                aide=("Dans le volet « protection », vérifiez à quel pays s'applique chaque document (7 et 8).",
                      "Pour chaque question : la règle, sa source, puis ce qu'elle change pour Inès et pour Yanis.",
                      "« D'après le document …, seul … peut décider de… Dans notre cas, cela signifie que… »")),
        3: dict(q=["Yanis : auteur, victime, ou les deux ? Appuyez-vous sur ses mots.", "Ce que cela change pour la suite."],
                aide=("Relisez le document 10 en soulignant ce que Yanis a fait, puis ce qu'il a subi.",
                      "Être victime n'efface pas l'acte ; avoir commis l'acte n'efface pas la protection.", None)),
        4: dict(q=["La mesure éducative proposée par la commission.", "Contradictoire, individualisation, proportionnalité : ce que les observateurs ont vérifié."],
                aide=("La carte de la proviseure rappelle ce que la commission peut faire, et ce qu'elle ne peut pas.",
                      "Une mesure éducative dit ce que l'élève fait, avec qui, pendant combien de temps, et ce qu'il répare.",
                      "« La commission propose que Yanis… accompagné par… jusqu'au… »")),
        5: dict(q=["L'arbre de l'incident et l'arbre de la protection, en quelques étapes chacun. Où est le point de bascule ?", ("La proposition écrite à la proviseure, communication comprise.", 12)],
                aide=("Vos quatre volets fournissent les branches : droit, harcèlement, protection, communication.",
                      "Un arbre à compléter : « Un élève est-il en danger ? » Oui : … Non : « Les faits sont-ils établis ? » Oui : … Non : …",
                      "« 1. Protéger : … 2. Établir les faits : … 3. Décider (vous seule) : … 4. Communiquer : … »")),
    },
    retenir=[
        ("Protéger d'abord", "La protection de l'élève passe avant la procédure. Les deux circuits avancent ensuite en parallèle."),
        ("Le contradictoire", "En France, l'élève a au moins deux jours ouvrables pour se défendre quand le chef d'établissement décide seul. Il est informé de son droit de garder le silence."),
        ("Procédure automatique", "En France, une procédure disciplinaire est engagée d'office en cas de harcèlement ou de violence verbale envers un personnel."),
        ("La commission éducative", "Elle comprend au moins un parent et un professeur. Elle cherche une réponse éducative et ne sanctionne pas."),
        ("Selon le statut", "En gestion directe, une sanction peut être contestée devant le tribunal administratif de Paris. Ailleurs, le droit local s'applique."),
    ],
    verifier=["Le circuit de protection et les autorités locales compétentes", "Les sanctions et les délais de mon règlement intérieur", "Le circuit de remontée des incidents vers l'AEFE, à faire confirmer par la zone"],
    liens=[("Éduscol : le principe du contradictoire (PDF)", CONTRA), ("Éduscol : les procédures disciplinaires", DISC), ("AEFE : circulaire sur les instances (PDF)", INST)],
    slides=[dict(t="points", titre="Le droit disciplinaire français, en quatre repères", points=["Au moins deux jours ouvrables pour se défendre, si le chef d'établissement décide seul", "L'élève est informé de son droit de garder le silence", "Procédure engagée d'office : harcèlement, violence verbale envers un personnel, acte grave", "Conseil de discipline obligatoire : violence physique envers un personnel, arme"], source="Code de l'éducation, art. R. 421-10-1 et R. 511-12-1 ; Éduscol, 2026"),
            dict(t="deux", titre="Et dans mon établissement AEFE ?", a=("Gestion directe", ["Recours gracieux auprès de l'AEFE", "Puis tribunal administratif de Paris"]), b=("Conventionné ou partenaire", ["Recours selon le droit local", "Le règlement intérieur et le contrat avec la famille comptent"]), source="Circulaire AEFE n° 0732 du 21 juin 2022 ; à vérifier avec la direction")],
)

T["Faire vivre la démocratie scolaire"] = dict(
    etapes={
        2: dict(missions=True,
                q=["Votre phrase choc, votre chiffre et votre question à la direction."],
                aide=("Vérifiez combien d'élèves ont répondu, parmi combien, et par quel canal (documents 5 et 6).",
                      "Pour un résultat, dites toujours : combien de réponses, sur combien d'élèves, recueillies comment.",
                      "« … élèves sur … ont répondu, tous issus de… On peut donc dire que… mais pas que… »")),
        3: dict(q=["Votre question réécrite, avec ses réponses possibles.", "Votre mode de diffusion : qui, comment, jusqu'à quand.", "Les biais trouvés par l'autre équipe, et vos corrections."],
                aide=("Reprenez la question des élus et entourez chaque mot qui pousse vers une réponse.",
                      "Contrôlez cinq points : mots neutres, une seule idée, choix équilibrés, « sans avis » possible, tous les niveaux touchés.",
                      "« Parmi ces usages, lequel vous serait le plus utile ? » plutôt que « Voulez-vous enfin… ? »")),
        4: dict(q=["Deux points forts, une question et une suggestion donnés à l'élu."],
                aide=("La carte de M. Vidal annonce son objection : préparez-la.", "Le coach décrit ce qu'il a entendu. Il ne réécrit pas le discours.", None)),
        5: dict(q=["Que faites-vous avec les rédacteurs, le cuisinier et les élèves ?", "Qui peut décider d'un retrait, et dans quel cas ?"],
                aide=("Les documents 3 et 4 disent ce que permettent les droits des lycéens et qui décide.",
                      "Distinguez trois sujets : l'exactitude des faits, l'atteinte à une personne, la liberté d'expression.",
                      "« Je comprends votre colère. Avant de parler de retrait, je vais… »")),
        6: dict(q=[("La feuille de route des élus : dates, actions, responsables, retour aux élèves.", 12)],
                aide=("Partez de la date de la réunion et du conseil d'établissement, puis remontez.",
                      "Une ligne par étape : date, action, qui la mène, preuve qu'elle est faite. Réservez une ligne au retour aux élèves.",
                      "« Plutôt que bloquer l'entrée, nous proposons aux élus de… »")),
    },
    retenir=[
        ("L'échelle de participation", "Roger Hart distingue la participation de façade et le pouvoir d'agir réel. Informer n'est pas consulter, consulter n'est pas décider."),
        ("Présider et accompagner", "Le chef d'établissement préside le CVL et le CVC. Le CPE forme, conseille et soutient les élus."),
        ("Un vice-président lycéen", "Les élus lycéens du CVL choisissent parmi eux un vice-président, pour un an."),
        ("Le règlement intérieur", "Le conseil d'établissement l'adopte après avoir consulté notamment le CVL."),
        ("Le retour aux élèves", "Une demande refusée et expliquée abîme moins la confiance qu'une promesse oubliée."),
    ],
    verifier=["La composition réelle du CVL et du CVC", "La façon dont les décisions sont rendues aux élèves", "L'existence d'un inter-CVL dans ma zone"],
    liens=[("AEFE : circulaire sur les instances (PDF)", INST)],
    slides=[dict(t="points", titre="Le CVL et le CVC dans le réseau AEFE", points=["Le chef d'établissement préside les deux conseils", "CVL : dix lycéens élus, avec un vice-président choisi parmi eux pour un an", "CVC : il propose sur la scolarité, le bien-être, le climat scolaire", "Le CVL est consulté avant l'adoption du règlement intérieur", "L'inter-CVL de zone relie les élus des établissements"], source="Circulaire AEFE n° 0732 du 21 juin 2022")],
)

T["Une matinée dans la peau du CPE"] = dict(
    etapes={
        1: dict(q=["Les trois critères qui guideront vos priorités."],
                aide=("Relisez les trois principes de la page d'accueil de la formation.",
                      "Trois niveaux aident à trier : une personne est en danger ; un service s'arrête ; une demande peut attendre.", None)),
        2: dict(grille=dict(id="jour", titre="Notre journal des décisions", cols=["Critère et priorité", "Décision", "Qui agit ? Trace, suivi"], rows=["07:50", "08:05", "08:20", "08:40", "08:45", "08:50", "08:55", "09:05", "09:10"], sens="row",
                            note="Une ligne par événement, au moment où il arrive. Des fonctions, jamais de noms d'élèves."),
                aide=("Le tableau des postes (document 2) dit qui est vraiment disponible à chaque créneau.",
                      "Pour chaque événement : danger ou non ? qui peut agir à ma place ? que puis-je reporter, et jusqu'à quand ?",
                      "Pour refuser sans fermer la porte : « Je ne peux pas faire cela, parce que… En revanche, je peux tout de suite… »")),
        3: dict(q=["Votre réponse au père.", "Votre réponse à la proviseure.", ("Le point écrit de 11 h.", 12)],
                aide=("Votre journal contient toute la matière : décision, critère, personne qui agit.",
                      "Séparez ce qui se dit de vive voix et ce qui s'écrit. Pas de nom, pas d'information de santé dans l'écrit.",
                      "« À 11 h : … situations traitées, … en cours. Une situation relève de la protection : je vous en ai parlé de vive voix. »")),
        4: dict(q=["Ce que le groupe retient de l'analyse, sans nommer ni juger l'exposant."],
                aide=("La grille du document 3 fixe les étapes et les temps.", "En clarification, une question commence par « Quand… », « Qui… », « Qu'as-tu vu… ». « Pourquoi n'as-tu pas… » est déjà un conseil.", None)),
    },
    retenir=[
        ("L'ordre des priorités", "Un élève en danger, la sécurité de tous, la continuité du service, puis le reste."),
        ("Jamais seul", "Une fouille, une décision d'exclusion, une information de santé, un signalement : la direction ou le professionnel compétent est toujours associé."),
        ("Danger immédiat", "Si personne ne prend en charge un danger grave et immédiat, j'appelle moi-même les secours, puis je garde une trace."),
        ("Un bulletin envoyé par erreur", "C'est une violation de données : la direction est informée aussitôt et décide de la suite avec le délégué à la protection des données."),
        ("Le praticien réflexif", "Pour Donald Schön, on apprend en revenant sur l'action : ce que j'ai décidé, sur quel critère, ce que je referais."),
    ],
    verifier=["Les numéros d'urgence du pays et le circuit d'alerte", "La règle locale pour les sorties facultatives et obligatoires", "Qui me remplace, et qui je préviens, quand je suis seul"],
    liens=[("Éduscol : protection de l'enfance", "https://eduscol.education.gouv.fr/4350/protection-de-l-enfance")],
    slides=[dict(t="points", titre="Ce que je ne fais jamais seul", points=["Fouiller un élève ou son sac", "Laisser partir un élève sans l'autorisation prévue", "Diffuser une information de santé ou le récit d'un enfant", "Réparer sans rien dire un envoi de données par erreur", "Décider d'une exclusion"], source="Repères français ; à croiser avec le règlement intérieur et le droit local")],
)


def norm_q(q):
    return (q, 4) if isinstance(q, str) else (q[0], q[1])


def appliquer(ateliers):
    """Attache le travail d'équipe à chaque étape et ajoute les apports au bilan."""
    for a in ateliers:
        t = T[a["titre"]]
        a["travail"] = t["etapes"]
        a["retenir"], a["verifier"], a["liens_retenir"] = t["retenir"], t["verifier"], t["liens"]
        sl = a["slides"]
        sl[0]["sous"] = f"Bilan de l'atelier {a['n']} · {a['titre']}"
        a["slides"] = sl[:-1] + t["slides"] + sl[-1:]


def cartes(a, doc):
    """Titre et précision de chaque carte, lus dans le document imprimable."""
    import html as _h
    import re as _r
    out = []
    for c in _r.findall(r'<div class="card">(.*?)</div>', a["docs"][doc - 1]["html"], _r.S):
        h = _r.search(r"<h4>(.*?)</h4>", c, _r.S)
        t, d = (h.group(1), _r.sub(r"<[^>]+>", "", c[h.end():])) if h else (_r.sub(r"^\d+ · ", "", c), "")
        out.append([_h.unescape(t.strip()), _h.unescape(d.strip())])
    return out


def questions(a):
    """Liste ordonnée des champs d'équipe (page, PDF, administration)."""
    out = []
    for i, p in enumerate(a["phases"], 1):
        w = a["travail"].get(i)
        if not w:
            continue
        base = dict(e=i, et=p["titre"])
        ct = w.get("cartes")
        if ct:
            out.append(dict(base, k=f"a{a['n']}:e{i}:c", q=ct["titre"], cartes=cartes(a, ct["doc"]), cases=ct["cases"], deck=ct["deck"], note=ct["note"], hesite=ct.get("hesite", False)))
        if w.get("missions"):
            for gi, g in enumerate(a["groupes"], 1):
                out.append(dict(base, k=f"a{a['n']}:e{i}:m{gi}", q=g["nom"] + " · " + g["angle"], d=g["questions"]))
        g = w.get("grille")
        if g:
            pre = "a2:cal" if g["id"] == "cal" else f"a{a['n']}:e{i}:{g['id']}"
            out.append(dict(base, k=pre, q=g["titre"], cols=g["cols"], rows=g["rows"], sens=g["sens"]))
        for qi, q in enumerate(w.get("q", []), 1):
            out.append(dict(base, k=f"a{a['n']}:e{i}:q{qi}", q=norm_q(q)[0]))
    return out
