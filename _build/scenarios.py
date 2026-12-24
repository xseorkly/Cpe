# -*- coding: utf-8 -*-
"""Scénarisation des neuf ateliers.

Chaque atelier a son propre moteur pédagogique, pour éviter que les stagiaires
retrouvent neuf fois le même déroulé. Ce fichier fixe, pour chaque atelier :
- moteur    : les trois modalités qui le caractérisent (affichées en tête) ;
- materiel  : le matériel à préparer ;
- phases    : les étapes, avec leur format, leur durée, leur modalité,
              la consigne aux stagiaires et la conduite du formateur.

Les contenus (situation, documents, attendus, diaporama) restent dans
ateliers.py et atelier_annee.py.
"""

ROLES = "Animateur · gardien du temps · rapporteur · avocat du diable (il défend la position inverse de celle du groupe)"

# Même échelle aux deux votes de l'atelier 6, pour pouvoir comparer.
BAROMETRE_MILA = ["1 · Un simple problème de règlement", "2 · Une gêne passagère, à organiser", "3 · Une vraie difficulté, à comprendre", "4 · Une situation préoccupante, à suivre de près", "5 · Une élève qui pourrait être en danger"]

S = {}

# ---------------------------------------------------------------- 1
S["Découvrir mon métier de CPE"] = dict(
    moteur=["Débat mouvant", "Dossier en quatre volets", "Discours au conseil pédagogique"],
    materiel=["Deux affichettes « D'accord » et « Pas d'accord » aux deux bouts de la salle", "Un dossier documentaire complet par équipe", "Document 9 imprimé à part", "Une affiche A3 par équipe", "Chronomètre"],
    phases=[
        dict(titre="Le débat mouvant", format="Débat mouvant", duree=10, modalite="Toute la salle, debout",
             consigne="Le formateur lit quatre affirmations. Pour chacune, placez-vous du côté « d'accord » ou « pas d'accord » de la salle : pas de milieu possible. Deux volontaires de chaque côté justifient leur choix en une phrase. Notez ensuite vos quatre positions.",
             affirmations=["Le CPE est d'abord là pour faire respecter l'ordre.", "Un CPE peut décider d'exclure un élève de cours.", "Le CPE doit soutenir les professeurs en toutes circonstances.", "Un élève peut tout confier au CPE : il gardera le secret."],
             conduite="Lire chaque affirmation sans commentaire. Interdire la position médiane. Noter au tableau la répartition de la salle : elle sera rejouée à la fin."),
        dict(titre="Le dossier en quatre volets", format="Enquête partagée et affiche", duree=40, modalite="En équipe",
             consigne="Lisez d'abord votre boîte de réception et le mot de Mme Martel (10 minutes). Répartissez-vous les quatre volets ou traitez-les ensemble, comme vous préférez (15 minutes). Ne croyez aucun document sur parole : vérifiez d'où il vient, de quand il date et à qui il s'applique. Si vous avez partagé le travail, chacun présente ensuite son volet aux autres, puis l'équipe répond ensemble aux deux dernières questions (15 minutes).",
             docs=[1, 2], dossier=True, mission=True, roles=True,
             affiche="Les textes qui font foi pour vous · les lignes de la fiche de poste à faire réviser · les douze messages rangés sous quatre verbes : je décide, je conseille, je coopère, je signale.",
             conduite="Ne pas désigner les pièges. Circuler avec les questions dérangeantes. Annoncer le temps de lecture, d'enquête, puis de mise en commun. Vérifier que chaque membre peut expliquer un volet qu'il n'a pas traité. Les affiches restent au mur jusqu'au discours."),
        dict(titre="Le rebondissement", format="Message reçu", duree=15, modalite="En équipe",
             consigne="Mardi, 17 h 12 : lisez le document 9. Faut-il répondre à M. Garnier, quand, par quel canal ? Écrivez mot pour mot la première phrase que vous lui direz.",
             docs=[9],
             conduite="Distribuer le document 9 sans commentaire. Exiger une phrase exacte, pas une intention. En faire lire trois et faire voter la plus juste."),
        dict(titre="Le discours", format="Prise de parole chronométrée", duree=35, modalite="En équipe, puis trois passages devant la salle",
             consigne="Préparez en équipe l'intervention de trois minutes au conseil pédagogique (15 minutes). Puis trois équipes la prononcent devant la salle, qui joue les professeurs ; un stagiaire joue M. Garnier et pose une question. La salle vérifie les critères de réussite.",
             production=True,
             conduite="Chronométrer strictement trois minutes. La salle évalue avec les critères de réussite. Donner la parole à « M. Garnier » à la fin de chaque passage."),
        dict(titre="Le débat, rejoué", format="Débat mouvant", duree=10, modalite="Toute la salle, debout",
             consigne="Les quatre affirmations sont relues. Replacez-vous. Ceux qui ont changé de côté expliquent ce qui les a fait bouger.",
             rappel=True,
             conduite="Comparer avec la répartition notée au début. Faire parler en priorité ceux qui ont changé de côté."),
    ],
)

# ---------------------------------------------------------------- 2
S["Construire mon année de CPE"] = dict(
    moteur=["Course aux cartes", "Frise murale", "Marche des calendriers"],
    materiel=["Une frise murale septembre–juillet par équipe (papier kraft), à quatre lignes de couleur, si l'on travaille au mur", "Les douze cartes « moments forts » découpées par équipe", "Post-it de trois couleurs pour la marche des calendriers", "Document 10 lu par le formateur"],
    phases=[
        dict(titre="La course aux cartes", format="Jeu chronométré", duree=10, modalite="En équipe, à l'écran ou au mur",
             consigne="Lisez le message de la proviseure et l'agenda de Mme Martel. Puis, sans autre document, placez les douze cartes « moments forts » sur votre frise de septembre à juillet, à l'écran ci-dessous ou au mur avec les cartes découpées. Vous avez 6 minutes. Marquez les trois cartes sur lesquelles l'équipe a hésité.",
             docs=[1, 2, 8], roles=True,
             conduite="Lancer le chrono à voix haute et annoncer les dernières 60 secondes. Ne rien corriger : les erreurs nourriront la marche des calendriers."),
        dict(titre="Construire le calendrier", format="Enquête documentaire sur la frise", duree=30, modalite="En équipe",
             consigne="Répartissez-vous les quatre volets ou traitez-les ensemble, comme vous préférez : démocratie scolaire, équipe AED, suivi des élèves, prévention et pilotage. Avec le dossier, corrigez vos cartes et remplissez le calendrier ci-dessous. Pour chaque moment : quoi, qui pilote, avec qui, date au plus tard. Gardez les dix dernières minutes pour relire l'ensemble et repérer les dates qui se gênent.",
             dossier=True, mission=True, mission_titre="Une ligne de l'année par équipe", planner=True,
             conduite="Relancer avec les questions dérangeantes, en particulier sur les élections « en novembre » et le renouvellement des AED en juin."),
        dict(titre="La marche des calendriers", format="Galerie", duree=20, modalite="Les équipes tournent d'une frise à l'autre",
             consigne="Les frises sont affichées. Toutes les 3 minutes, votre équipe passe à la frise suivante et y colle trois post-it : rouge pour un oubli, orange pour une collision de dates, vert pour une bonne idée à reprendre. De retour devant votre frise, lisez ce que les autres y ont laissé.",
             conduite="Donner le signal pour passer au calendrier suivant toutes les 3 minutes. S'il n'y a qu'une équipe, projeter son calendrier et chercher ensemble les oublis. Faire nommer à voix haute les deux collisions les plus citées."),
        dict(titre="Flash info", format="Annonce du formateur", duree=15, modalite="En équipe",
             consigne="Le formateur annonce trois nouvelles comme un flash d'information (document 10). Reprenez votre frise : que déplacez-vous, que maintenez-vous coûte que coûte, que préparez-vous pour la visite de l'inspecteur ?",
             docs=[10],
             conduite="Lire le document 10 sur le ton d'un flash radio, sans le distribuer d'abord. Exiger une liste en deux colonnes : ce qui bouge, ce qui ne bouge pas."),
        dict(titre="La page pour la proviseure", format="Production", duree=30, modalite="En équipe",
             consigne="Mettez au propre le calendrier annuel sur une page : qui fait quoi et quand, et les périodes de vigilance de l'année (au moins trois), chacune avec votre arbitrage.",
             production=True,
             conduite="Photographier chaque calendrier. Comparer devant la salle deux choix opposés sur la formation des délégués ou les entretiens d'AED."),
        dict(titre="Le post-it de lundi", format="Engagement individuel", duree=5, modalite="Individuel",
             consigne="Sur un post-it, écrivez les trois dates que vous vérifierez dès lundi dans votre établissement. Collez-le sur votre carnet : c'est votre premier geste de rentrée.",
             conduite="Inviter trois volontaires à lire leur post-it."),
    ],
)

# ---------------------------------------------------------------- 3
S["Organiser et piloter la vie scolaire"] = dict(
    moteur=["Pari", "Détectives des données", "Pitch face à la direction"],
    materiel=["Un dossier complet par équipe", "Calculatrices", "Document 10 envoyé par message ou lu à 7 h 30 précises", "Chronomètre"],
    phases=[
        dict(titre="Le pari", format="Vote à chaud", duree=10, modalite="Individuel",
             consigne="Lisez le message de la proviseure et le planning hérité. Votez, sans calculer, puis écrivez vos trois premières décisions pour lundi.",
             docs=[1, 2], vote=dict(id="v1", question="Les retards du matin ont-ils baissé de 26 % en septembre ?", options=["Oui, le tableau le montre", "Oui, mais moins que 26 %", "Non", "Impossible à dire avec ces données"]),
             conduite="Annoncer la répartition des votes sans commentaire. La plupart des stagiaires votent « oui »."),
        dict(titre="Les détectives des données", format="Enquête et mur des preuves", duree=30, modalite="En équipe, dossier complet",
             consigne="Le dossier contient plusieurs pièges. Répartissez-vous les quatre volets ou traitez-les ensemble, comme vous préférez, et faites vous-mêmes les calculs. Chaque piège trouvé s'écrit comme une « preuve », en ligne ou sur un post-it au mur, avec sa justification : un calcul ou un document. La première équipe qui a trois preuves validées choisit son ordre de passage devant la direction.",
             dossier=True, mission=True, mission_titre="Les quatre volets de l'enquête", mission_label="Volet", roles=False,
             affiche="Le mur des preuves : un post-it par piège, avec le calcul ou le document qui le démontre.",
             conduite="Ne valider une preuve que si elle est justifiée par un calcul ou un document. Annoncer à voix haute quand une équipe a trois preuves. Les pièges attendus : le jour férié de S3, la panne de saisie de S2, le portillon fermé et l'arrivée simultanée des cars."),
        dict(titre="Le casse-tête du planning", format="Défi chronométré au mur", duree=30, modalite="En équipe",
             consigne="Construisez le planning de lundi sur une grande feuille au mur, avec des post-it au nom de chaque AED, en respectant toutes les règles du document 8. Comptez les postes à tenir et les postes possibles. S'il en manque, quel arbitrage proposez-vous ? Ajoutez au moins une action qui ne relève pas du planning des AED.",
             conduite="Afficher le chronomètre. Faire vérifier chaque case contre le document 8 par une autre équipe, ou par un membre qui n'a pas rempli la case."),
        dict(titre="Vendredi, 7 h 30", format="Message en temps réel", duree=15, modalite="En équipe",
             consigne="Le formateur vous envoie le document 10 à l'instant. Vous avez 8 minutes pour recomposer le planning et rédiger le message à l'équipe.",
             docs=[10],
             conduite="Envoyer le document par message, ou le lire, sans prévenir. Le temps court fait partie de l'exercice."),
        dict(titre="Le pitch devant la direction", format="Pitch debout avec contradicteur", duree=40, modalite="En équipe, puis 2 minutes debout devant M. Vidal",
             consigne="Rédigez la note d'une page à la proviseure (20 minutes). Puis présentez-la en deux minutes à M. Vidal, joué par le formateur, qui prépare le conseil d'établissement et vous interrompt avec ses objections : tenez vos chiffres sans perdre la relation.",
             production=True,
             conduite="Jouer M. Vidal : « Un graphique en baisse suffira. Ne compliquez pas. » Les autres équipes notent la meilleure réponse entendue."),
        dict(titre="Le ticket de sortie", format="3-2-1", duree=10, modalite="Individuel",
             consigne="Comparez avec votre pari du début. Puis écrivez : trois choses que vous regarderez désormais dans un tableau de chiffres, deux questions que vous poserez à votre direction, une action pour votre établissement.",
             rappel_vote="v1",
             conduite="Recueillir trois tickets à voix haute."),
    ],
)

# ---------------------------------------------------------------- 4
S["Animer et accompagner l'équipe AED"] = dict(
    moteur=["Phrase à chaud", "Forum-théâtre", "Réunion à cartes secrètes"],
    materiel=["Carte d'Antoine (document 14), remise au seul joueur d'Antoine", "Cartes secrètes de la réunion (document 15) découpées, distribuées face cachée aux six joueurs AED", "Une chaise « CPE » au centre de la salle", "Document 11 lu par le formateur"],
    phases=[
        dict(titre="La phrase à chaud", format="Tour de table oral", duree=10, modalite="Toute la salle",
             consigne="Lisez la scène de mardi. Antoine vient de parler devant toute l'équipe. Vous avez cinq secondes : à tour de rôle, dites à voix haute la phrase que vous lui répondez. Puis notez la vôtre.",
             docs=[1, 2],
             conduite="Faire le tour de la salle sans commenter. Noter au tableau trois réponses typiques : l'autorité, la fuite, la négociation."),
        dict(titre="Les quatre dossiers", format="Enquête partagée et affiche", duree=35, modalite="En équipe",
             consigne="Répartissez-vous les quatre volets ou traitez-les ensemble, comme vous préférez : le cadre, les écrits, les personnes, la réunion (20 minutes). Puis chacun présente son volet, et l'équipe discute les réponses avant de les valider (15 minutes).",
             dossier=True, mission=True, mission_titre="Les quatre volets de l'enquête", roles=True,
             affiche="Pour chaque volet : ce que l'on sait, ce qui pose problème, ce que nous proposons.",
             conduite="Annoncer le passage à la mise en commun au bout de 20 minutes. Demander à chaque équipe de contester au moins une de ses propres réponses. Ne pas signaler que la circulaire ne s'applique pas à Elsa."),
        dict(titre="Le forum-théâtre", format="Forum-théâtre", duree=25, modalite="Deux joueurs au centre, toute la salle en public",
             consigne="Un volontaire joue le CPE, un autre joue Antoine, avec les cartes du document 12 ; le joueur d'Antoine reçoit en plus du formateur une carte que personne d'autre ne lit. Le public peut dire « Stop ! » à tout moment, prendre la place du CPE et rejouer la dernière réplique autrement. On ne remplace jamais Antoine.",
             docs=[12],
             conduite="Remettre la carte d'Antoine (document 14) au seul joueur d'Antoine. Lancer la scène, puis encourager les premiers « Stop ! ». Après chaque remplacement, demander à Antoine ce qu'il a ressenti. Viser quatre à cinq remplacements."),
        dict(titre="La réunion à cartes secrètes", format="Simulation", duree=20, modalite="1 CPE, 6 AED, observateurs",
             consigne="Chaque joueur AED reçoit du formateur une carte qu'il garde secrète. Le CPE conduit la réunion pendant 12 minutes et doit obtenir deux décisions, chacune avec un responsable et une date. Les observateurs rendent compte en premier.",
             conduite="Distribuer face cachée les cartes du document 15. Choisir comme CPE un stagiaire qui n'a pas joué au forum-théâtre. En petit effectif, garder trois AED : Antoine, Bérénice et David. Arrêter à 12 minutes, même sans décision."),
        dict(titre="Lundi, 8 h 50 : la convocation", format="Le formateur joue la proviseure", duree=15, modalite="En équipe",
             consigne="La proviseure vous convoque (document 11). Préparez en équipe votre réponse en trois volets : l'élève et sa famille, l'équipe, la direction. Une équipe vient la donner « en direct » au formateur.",
             docs=[11],
             conduite="Jouer Mme Laurent, ferme et pressée : « Depuis quand saviez-vous ? » Ne pas laisser l'équipe s'en tirer par une généralité."),
        dict(titre="La charte", format="Charte affichée et signée", duree=25, modalite="En équipe",
             consigne="Écrivez la charte de transmissions de l'équipe sur une affiche (20 minutes), et signez-la comme vous la feriez signer à votre équipe. Vérifiez chaque critère de réussite. Terminez, chacun pour soi, par une phrase que vous ne direz plus jamais à un AED.",
             production=True, affiche="La charte : cinq règles vérifiables au moins, dont une sur les outils autorisés et une sur la confidentialité, et les signatures du groupe.",
             conduite="Lire deux chartes. Recueillir quelques « phrases que je ne dirai plus »."),
    ],
)

# ---------------------------------------------------------------- 5
S["Comprendre les adolescents"] = dict(
    moteur=["Mur des étiquettes", "Jeu des points de vue", "Cercle des regards"],
    materiel=["Un dossier complet par équipe", "Document 9 imprimé à part", "Modèle de grille (document 12), un par équipe", "Post-it et un pan de mur libre"],
    groupes=[
        dict(nom="Le regard de Mme Roche", angle="Que voit-elle, et qu'est-ce qui est fondé dans sa demande ?",
             questions=["Réécrivez ses fiches d'incident en ne gardant que les faits observables.", "Qu'est-ce qui est légitime dans sa demande ? Qu'est-ce qui ne l'est pas ?", "De quoi aurait-elle besoin pour continuer à faire cours à Noah ?"],
             docs=[1, 2, 3]),
        dict(nom="Le regard d'Antoine", angle="Sur quoi repose « il le fait exprès » ?",
             questions=["Quels faits fondent cette lecture ? Lesquels la contredisent ?", "Dans l'article affiché, qu'est-ce qui est solide ? Qu'est-ce qui est abusif ?", "Quel effet produit cet affichage sur l'équipe ?"],
             docs=[2, 4, 6, 10]),
        dict(nom="Le regard de Camille et de Mme Okafor", angle="Pourquoi Noah va-t-il bien avec elles ?",
             questions=["Que font-elles concrètement qui fonctionne ?", "Quelles compétences psychosociales sont en jeu pour Noah ?", "Comment transformer leur pratique en consigne pour toute l'équipe ?"],
             docs=[4, 7]),
        dict(nom="Le regard de la famille et de l'infirmière", angle="Que sait-on, que ne sait-on pas ?",
             questions=["Que dit la mère, et que ne dit-elle pas ?", "Que faire de la proposition de « test TDAH » ?", "Que peut-on attendre de l'infirmière, et dans quel cadre ?"],
             docs=[5, 8, 3, 11]),
    ],
    phases=[
        dict(titre="Le mur des étiquettes", format="Mur des étiquettes", duree=10, modalite="Individuel, puis au mur",
             consigne="Lisez le message de Mme Roche. Sur un post-it, écrivez le premier mot qui vous vient pour décrire Noah. Collez-le au mur sans le commenter, et notez-le ici.",
             docs=[1],
             conduite="Laisser le mur se remplir en silence. Ne rien dire des mots choisis : ils seront relus à la fin."),
        dict(titre="Le jeu des points de vue", format="Jeu de rôles de perspective", duree=30, modalite="En équipe, quatre regards d'adultes",
             consigne="Quatre adultes, quatre regards sur Noah. Prenez-en un chacun, ou travaillez-les ensemble. Pour chaque regard, préparez avec le dossier la défense la plus solide. Ce que vous découvrez qui le contredit, gardez-le aussi : il faudra le dire.",
             dossier=True, mission=True, mission_titre="Les quatre regards", roles=True,
             affiche="Pour chaque adulte : ce qu'il voit, ce qui le fonde, ce qui le contredit. Vous vous en servirez au cercle.",
             conduite="Exiger que chaque regard soit défendu honnêtement, y compris ceux d'Antoine et de Mme Roche. Repérer l'article piège sans le désigner."),
        dict(titre="Le cercle des regards", format="Cercle structuré", duree=25, modalite="En équipe, puis toute la salle",
             consigne="Dans l'équipe, présentez les quatre regards, deux minutes chacun. Les autres ne peuvent poser que des questions de clarification, pas donner d'avis. Puis écrivez ensemble trois faits, deux hypothèses et les informations qui manquent. La salle compare ensuite ses listes.",
             conduite="Faire respecter strictement la règle : questions de clarification seulement. Écrire au tableau les faits sur lesquels toutes les équipes sont d'accord."),
        dict(titre="Jeudi : la mère revient", format="Le document qui change tout", duree=15, modalite="En équipe",
             consigne="Lisez le document 9. Que faites-vous du compte rendu de la psychologue ? À qui transmettez-vous quoi, et sous quelle forme ? Que répondez-vous à Mme Roche ?",
             docs=[9],
             conduite="Le document oppose deux pressions : tout diffuser et se défausser. Exiger une réponse précise à chacune."),
        dict(titre="La grille et la réponse", format="Production", duree=30, modalite="En équipe",
             consigne="Complétez d'abord le modèle de grille d'observation (document 12) : qui observe, quand, à qui la grille est remise (10 minutes). Puis rédigez votre réponse écrite à Mme Roche (20 minutes). Vérifiez chaque critère de réussite.",
             docs=[12], production=True,
             conduite="Vérifier qu'aucune grille ni aucune réponse ne contient de jugement, d'information de santé ou de formulation diagnostique. Faire lire deux réponses à Mme Roche."),
        dict(titre="On décolle les étiquettes", format="Mur des étiquettes et vote", duree=10, modalite="Toute la salle, puis individuel",
             consigne="Retournez au mur. Décollez chaque étiquette qui ne résiste pas aux faits du dossier. Puis votez : faut-il exclure Noah des cours de français jusqu'aux vacances ?",
             vote=dict(id="v1", question="Faut-il exclure Noah des cours de français jusqu'aux vacances ?", options=["Oui", "Non", "Oui, mais pas comme ça", "Je ne peux pas encore répondre"]),
             rappel=True,
             conduite="Faire décoller les post-it par ceux qui ne les ont pas écrits. Compter ce qui reste au mur."),
    ],
)

# ---------------------------------------------------------------- 6
S["Accompagner un élève et sa famille"] = dict(
    moteur=["Baromètre", "Dossier pièce par pièce", "Entretien et aquarium"],
    materiel=["Un baromètre dessiné au tableau, de « simple problème de retard » à « élève qui pourrait être en danger »", "Un dossier complet par équipe", "Cartes secrètes du document 11 découpées : une carte « Mila » par équipe, une carte « le père » pour l'aquarium", "Document 10 imprimé à part, remis d'abord aux seules équipes où Mila a parlé", "Six chaises en cercle pour l'aquarium"],
    phases=[
        dict(titre="Le baromètre", format="Baromètre", duree=10, modalite="Individuel",
             consigne="Lisez le message du professeur principal. Où placez-vous Mila sur le baromètre ? Votez, puis écrivez ce que vous lui diriez si vous la croisiez maintenant.",
             docs=[2], vote=dict(id="v1", question="À ce stade, où placez-vous la situation de Mila ?", options=BAROMETRE_MILA),
             conduite="Reporter les votes sur le baromètre au tableau avec des aimants ou des croix."),
        dict(titre="Le dossier pièce par pièce", format="Révélation progressive", duree=25, modalite="En équipe",
             consigne="Le formateur annonce une pièce du dossier toutes les trois minutes, dans cet ordre : 1, 5, 3, 4, 6, 7, puis 8. N'ouvrez que la pièce annoncée. Lisez-la ensemble, répondez aux questions du volet qui la concerne et déplacez votre curseur sur le baromètre.",
             dossier=True, mission=True, mission_titre="Les questions à se poser au fil des pièces", mission_label="Volet", roles=True,
             conduite="Annoncer chaque pièce à voix haute et faire déplacer les curseurs au tableau. Marquer un temps sur la pièce 5 et sur le courriel du père."),
        dict(titre="L'entretien, en équipe puis en aquarium", format="Entretien en équipe, puis aquarium", duree=35, modalite="En équipe, puis un cercle de six chaises",
             consigne="Dans l'équipe, jouez l'entretien avec Mila (15 minutes) : le joueur de Mila reçoit du formateur une carte que le CPE ne lit pas. Un membre joue le CPE, un autre Mila, les autres observent : ils seront prioritaires pour l'aquarium. Puis l'entretien avec le père se joue en aquarium (15 minutes) : deux joueurs au centre, et une chaise vide que n'importe qui peut venir occuper pour remplacer le CPE.",
             docs=[9],
             conduite="Distribuer les cartes secrètes (document 11) aux joueurs de Mila, puis au joueur du père. Ne remettre le document 10 qu'aux équipes où le CPE a ouvert la parole. Dans l'aquarium, encourager les relais sur la chaise vide."),
        dict(titre="Ce que Mila finit par dire", format="Vote des groupes : accompagner ou alerter ?", duree=15, modalite="En équipe",
             consigne="Lisez le document 10. Les équipes qui ne l'avaient pas obtenu le reçoivent maintenant : notez d'abord ce qui, dans votre entretien, a fermé la parole. Puis : est-ce une situation à accompagner ou une situation de danger ? Que répondez-vous à Mila ? Qui associez-vous, dans quel ordre ? Que devient la question des retenues ?",
             docs=[10],
             conduite="Faire voter les groupes : accompagner ou alerter ? Exiger une justification par les faits, pas par l'émotion."),
        dict(titre="Le compte rendu et le plan de suivi", format="Écriture à quatre mains sur affiche", duree=35, modalite="En équipe : deux écrivent, les autres relisent",
             consigne="Le compte rendu de l'entretien avec Mila, tel que votre équipe l'a joué et complété par le document 10, s'écrit à plusieurs mains sur une affiche : deux stagiaires écrivent, les autres relisent et barrent tout ce qui n'est pas un fait ou une parole rapportée (15 minutes). Puis rédigez le plan de suivi de Mila (20 minutes).",
             production=True, affiche="Le compte rendu : date, personnes présentes, faits, paroles entre guillemets, décisions, responsables, échéance. Les mots barrés restent visibles.",
             conduite="Lire deux plans de suivi : vérifier qu'ils informent les deux parents de la même façon et ne divulguent pas la confidence de Mila au-delà du nécessaire."),
        dict(titre="Le second baromètre", format="Baromètre et conseil à un collègue", duree=10, modalite="Individuel",
             consigne="Placez à nouveau Mila sur le baromètre et comparez avec votre premier vote. Puis écrivez le conseil que vous donneriez à un collègue débutant face à « une élève qui accumule les retards ».",
             vote=dict(id="v2", question="Après l'atelier, où placez-vous la situation de Mila ?", options=BAROMETRE_MILA),
             rappel_vote="v1",
             conduite="Comparer les deux baromètres au tableau."),
    ],
)

# ---------------------------------------------------------------- 7
S["Gérer un incident et protéger les élèves"] = dict(
    moteur=["Course contre la montre", "Dossier en quatre volets", "Commission éducative simulée"],
    materiel=["Les douze cartes du document 11 découpées par équipe", "Une frise 8 h 05 – 9 h 05 par équipe", "Un dossier complet par équipe", "Cartes du document 12 pour la commission, et cartes secrètes du document 13 pour les joueurs de Yanis et de son parent", "Chronomètre"],
    phases=[
        dict(titre="Les soixante premières minutes", format="Course contre la montre", duree=15, modalite="En équipe",
             consigne="Lisez ce que vous savez à 8 h 05 et le message des parents d'Inès. Puis placez les douze cartes sur une frise de 8 h 05 à 9 h 05, dans l'ordre où vous les feriez, à l'écran ci-dessous ou sur la table avec les cartes découpées du document 11. Mettez de côté celles que vous ne feriez jamais. Vous avez 6 minutes.",
             docs=[1, 2, 11], roles=True,
             conduite="Annoncer le temps restant toutes les deux minutes. Photographier chaque frise : elles seront comparées au bilan."),
        dict(titre="Les quatre questions", format="Enquête partagée et affiche", duree=40, modalite="En équipe",
             consigne="Le droit disciplinaire, le harcèlement, la protection, la communication. Répartissez-vous les quatre volets ou traitez-les ensemble, comme vous préférez (25 minutes). Puis mettez vos réponses en commun et cherchez ce qui se contredit d'un volet à l'autre (15 minutes).",
             dossier=True, mission=True, mission_titre="Les quatre volets de l'enquête",
             conduite="Annoncer la mise en commun au bout de 25 minutes. Dans le volet « La protection », un document piège : la fiche sur la protection de l'enfance en France. Vérifier que chaque équipe le repère."),
        dict(titre="Mardi, 14 h : Yanis", format="Le formateur joue Yanis", duree=15, modalite="Toute la salle interroge",
             consigne="Le formateur joue Yanis. Posez-lui vos questions, une par équipe. Puis lisez le document 10 : Yanis est-il auteur, victime, ou les deux ? Que change ce qu'il dit pour la suite ?",
             docs=[10],
             conduite="Jouer Yanis fermé, qui ne s'ouvre qu'aux questions ouvertes et non accusatrices. Refuser de nommer les terminales."),
        dict(titre="La commission éducative", format="Simulation à rôles", duree=30, modalite="Cinq rôles, le reste de la salle observe",
             consigne="Avec les cartes du document 12, jouez la commission éducative réunie pour Yanis (15 minutes). Attention : elle cherche une réponse éducative et ne prononce aucune sanction ; la procédure disciplinaire, elle, suit son propre circuit. Les observateurs vérifient les principes : contradictoire, individualisation, proportionnalité, protection de Yanis. Puis ils rendent compte.",
             docs=[12],
             conduite="Distribuer les rôles en veillant à ce que le CPE ne soit pas joué par un stagiaire déjà très présent. Remettre les cartes du document 13 aux seuls joueurs de Yanis et de son parent. Arrêter si Yanis est sommé de nommer les terminales : c'est le moment d'apprentissage."),
        dict(titre="Les deux arbres et la proposition", format="Arbres affichés", duree=40, modalite="En équipe",
             affiche="Deux arbres côte à côte, incident et protection, avec une flèche rouge au point de bascule.",
             consigne="Dessinez sur une affiche les deux arbres de décision, incident et protection, et marquez en rouge le point où l'un bascule dans l'autre (20 minutes). Puis rédigez la proposition écrite que vous remettez à la proviseure, communication comprise (20 minutes).",
             production=True,
             conduite="Afficher les arbres et les comparer aux frises du début."),
        dict(titre="Ma ligne rouge", format="Engagement individuel", duree=5, modalite="Individuel",
             consigne="Écrivez la ligne rouge que vous ne franchirez jamais, même sous la pression d'une famille ou de votre hiérarchie.",
             conduite="Inviter trois volontaires à lire leur ligne rouge."),
    ],
)

# ---------------------------------------------------------------- 8
S["Faire vivre la démocratie scolaire"] = dict(
    moteur=["Message à chaud", "Crash-test du questionnaire", "Répétition coachée"],
    materiel=["Un dossier complet par équipe", "Feuilles A4 pour les questionnaires réécrits", "Cartes du document 10 par équipe", "Document 11 : le formateur joue le gestionnaire"],
    phases=[
        dict(titre="Le message à Tom", format="Écrit flash", duree=10, modalite="Individuel",
             consigne="Lisez la demande des élus et le message de Tom. Vous avez 60 secondes pour répondre à Tom, comme sur une messagerie : trois lignes au plus.",
             docs=[1, 2],
             conduite="Chronométrer 60 secondes. Lire trois réponses : interdire, ignorer ou proposer autre chose."),
        dict(titre="Le diagnostic éclair", format="Enquête et restitution d'une minute", duree=25, modalite="En équipe",
             affiche="Une phrase choc, un chiffre, une question à poser à la direction.",
             consigne="Répartissez-vous les quatre volets ou traitez-les ensemble, comme vous préférez (15 minutes). Ne reprenez aucune conclusion des élus sans l'avoir vérifiée. Puis préparez une restitution d'une minute exactement pour toute l'équipe : une phrase choc, un chiffre, une question à la direction.",
             dossier=True, mission=True, mission_titre="Les quatre volets de l'enquête", roles=True,
             conduite="Couper chaque restitution à une minute pile."),
        dict(titre="Le crash-test du questionnaire", format="Atelier de conception", duree=25, modalite="En équipe, puis échange avec une autre équipe",
             consigne="Sur une feuille A4, réécrivez la question du questionnaire et la façon de le diffuser (12 minutes). Échangez avec une autre équipe : elle a 6 minutes pour trouver tous les biais qui restent dans le vôtre. Si vous êtes seuls, deux d'entre vous jouent les élèves et cherchent les biais. Corrigez.",
             conduite="Encourager les groupes à être impitoyables pendant le crash-test."),
        dict(titre="La répétition des élus", format="Répétition coachée", duree=20, modalite="En équipe : un élu, M. Vidal, un CPE coach",
             consigne="Avec les cartes du document 10, l'élu présente le projet en deux minutes à M. Vidal, qui l'interrompt une fois. Le CPE coach se tait, puis donne deux points forts, une question et une suggestion. Changez de rôle.",
             conduite="Rappeler que le CPE coach ne réécrit pas le discours à la place de l'élu."),
        dict(titre="Vendredi : le journal lycéen", format="Le formateur joue le gestionnaire", duree=15, modalite="En équipe",
             consigne="Le gestionnaire fait irruption : « Faites retirer ce journal, tout de suite ! » (document 11). Que faites-vous avec les rédacteurs, avec le cuisinier, avec les élèves ? Qui peut décider d'un retrait ?",
             docs=[11],
             conduite="Entrer en jouant le gestionnaire, en colère, journal à la main. Ne pas sortir du rôle avant d'avoir obtenu une réponse."),
        dict(titre="La feuille de route", format="Production", duree=25, modalite="En équipe",
             consigne="Rédigez la feuille de route des élus jusqu'à la réunion avec la direction, en y intégrant votre questionnaire testé et ce que vous retenez de l'affaire du journal. Terminez, chacun pour soi, par ce que vous ferez différemment lors des prochaines élections dans votre établissement.",
             production=True,
             conduite="Faire lire deux feuilles de route ; vérifier qu'aucune ne décide à la place des élus."),
    ],
)

# ---------------------------------------------------------------- 9
S["Une matinée dans la peau du CPE"] = dict(
    moteur=["Simulation chronométrée", "Analyse de pratique", "Lettre à soi-même"],
    materiel=["Les neuf événements imprimés séparément, ou révélés à l'écran", "Un téléphone pour les appels joués par le formateur", "Grille d'observation par observateur", "Chronomètre", "Enveloppes pour la lettre"],
    phases=[
        dict(titre="Mes trois critères", format="Écrit individuel", duree=10, modalite="En équipe : chacun jouera le CPE à son tour",
             consigne="Avant le premier événement, écrivez les trois critères qui guideront vos priorités. Ouvrez le journal des décisions et relisez le tableau des postes du jour.",
             docs=[1, 2],
             conduite="Exiger les trois critères écrits avant de commencer."),
        dict(titre="La matinée", format="Simulation chronométrée", duree=45, modalite="En équipe",
             consigne="Révélez les événements au signal du formateur, pas avant. Le rôle de CPE tourne à chaque événement : celui qui joue le CPE décide à voix haute, les trois autres observent et notent. Consignez chaque décision et son critère dans le journal. Vous ne pourrez pas tout traiter : choisissez.",
             sequence=[
                 ("07:50", "M. Bernard part à 8 h avec sa classe de 4e pour une sortie facultative au musée, qui se termine après les cours. Un élève n'a pas d'autorisation parentale signée. « Sa mère m'a dit oui au téléphone, je l'emmène. »"),
                 ("08:05", "Un élève de 6e confie à l'AED de l'accueil qu'il est seul chez lui depuis deux jours : ses parents sont en voyage et doivent rentrer samedi."),
                 ("08:20", "Un élève de 1re arrive en retard, les propos confus. L'AED du portail sent une forte odeur d'alcool."),
                 ("08:40", "Une mère appelle, furieuse : la photo de sa fille figure sur le site du lycée sans son accord. Elle parle de porter plainte."),
                 ("08:45", "M. Garnier vous amène un élève : « Il a un téléphone volé dans son sac, j'en suis sûr. Fouillez-le, c'est votre rôle. »"),
                 ("08:50", "Deux élus du CVL entrent dans votre bureau : ils veulent afficher dans le hall, ce midi, les résultats d'un sondage sur la cantine fait sur leur groupe de messagerie, sous le titre « 90 % des élèves dégoûtés »."),
                 ("08:55", "Camille vous prévient qu'Elsa est malade : l'étude de 10 h n'a plus de surveillant. Fabien propose de surveiller l'étude et la cour en même temps."),
                 ("09:05", "Un parent vous écrit : il a reçu par erreur, dans un courriel du lycée, le bulletin d'un autre élève."),
                 ("09:10", "La proviseure demande pour 11 h un point écrit et factuel sur la matinée."),
             ],
             conduite="Révéler un événement toutes les quatre à cinq minutes, sans attendre que le précédent soit traité. L'événement de 8 h 20 tombe volontairement pendant le traitement de celui de 8 h 05 ; ceux de 8 h 45 à 9 h 05 s'enchaînent pour créer la surcharge."),
        dict(titre="9 h 20 : deux appels, puis le point de 11 h", format="Le formateur joue au téléphone", duree=30, modalite="En équipe",
             consigne="Le formateur vous appelle deux fois (document 5). Répondez en direct (10 minutes). Puis rédigez, à partir de votre journal, le point écrit de 11 h à la proviseure (20 minutes). Vérifiez chaque critère de réussite.",
             docs=[5], production=True,
             conduite="Jouer le père depuis l'étranger, puis la proviseure. Exiger une réponse écrite à la proviseure."),
        dict(titre="L'analyse de pratique", format="Analyse de pratique entre pairs", duree=25, modalite="En équipe",
             consigne="Avec la grille du document 3, un membre du groupe expose la décision qui l'a le plus fait hésiter. Respectez strictement les étapes et les temps, puis recommencez avec un deuxième exposant.",
             docs=[3],
             conduite="Le formateur est garant du cadre : pas de conseil pendant la phase de clarification."),
        dict(titre="Mes trente premiers jours", format="Engagement individuel", duree=20, modalite="Individuel",
             consigne="Commencez votre plan des trente premiers jours avec le document 4 : au moins les deux priorités et leur preuve attendue. Vous le terminerez après la formation. Puis faites votre positionnement de fin de formation.",
             docs=[4],
             conduite="Laisser le temps du positionnement final sur le site."),
        dict(titre="La lettre à moi-même", format="Lettre à soi-même", duree=10, modalite="Individuel",
             consigne="Relisez vos trois critères du début. Puis écrivez une lettre à vous-même, à ouvrir dans trente jours : ce que vous voulez avoir fait, ce que vous ne voulez jamais faire. Elle reste privée : gardez-la dans votre carnet, ou remettez-la sur papier au formateur, sous enveloppe, pour qu'il vous la renvoie.",
             rappel=True,
             conduite="Distribuer les enveloppes. Proposer de photographier la lettre ou de l'envoyer par courriel différé."),
    ],
)


def appliquer(ateliers):
    for a in ateliers:
        sc = S.get(a["titre"])
        if not sc:
            continue
        a["moteur"] = sc["moteur"]
        a["phases"] = sc["phases"]
        if "groupes" in sc:
            a["groupes"] = sc["groupes"]
        a["formateur"]["materiel"] = sc["materiel"]
        a["formateur"]["deroule"] = [p["conduite"] for p in sc["phases"]]
