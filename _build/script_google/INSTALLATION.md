# Activer la réception des travaux (10 minutes, une seule fois)

Le script s'exécute dans votre compte Google. Il crée un dossier « Formation CPE - Travaux » dans votre Drive, avec un classeur de données et un sous-dossier par session et par atelier.

1. Ouvrez https://script.google.com avec le compte Google qui recevra les travaux, puis cliquez sur **Nouveau projet**.
2. Effacez le contenu affiché, collez tout le fichier `Code.gs`, puis enregistrez.
3. Dans les premières lignes, remplacez `A_REMPLACER` par un mot de passe d'administration d'au moins 10 caractères. **Prenez un mot de passe différent de celui de la formation** : cet espace contient les noms des collègues.
4. Facultatif : écrivez votre adresse dans `COURRIEL_NOTIFICATION` pour recevoir chaque PDF par courriel.
5. En haut, choisissez la fonction **installer**, cliquez sur **Exécuter**, puis acceptez les autorisations demandées par Google.
6. Cliquez sur **Déployer → Nouveau déploiement**, type **Application Web** :
   - Exécuter en tant que : **Moi**
   - Qui a accès : **Tout le monde**
7. Cliquez sur **Déployer** et copiez l'adresse qui se termine par `/exec`.
8. Collez cette adresse entre les guillemets dans `assets/config.js`, à la ligne `script: ""`, puis publiez le site.
9. Ouvrez `formateur/administration.html`, saisissez votre mot de passe d'administration et donnez un nom à la session.

**Après une modification du script :** Déployer → Gérer les déploiements → crayon → Version : Nouvelle version → Déployer. L'adresse ne change pas.

## Données personnelles

Le script enregistre le prénom, le nom, l'établissement et les réponses des stagiaires. Prévenez-les, faites valider ce traitement par le délégué à la protection des données de votre établissement, et effacez la session depuis l'administration quand vous n'en avez plus besoin.
