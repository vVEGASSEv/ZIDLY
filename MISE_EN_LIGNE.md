# Héberger ZIDLY 1.1

Ce pack publie l’application FastAPI sur Render et conserve les comptes, commerces, cartes et transactions dans PostgreSQL chez Neon. Le profil Render configuré est gratuit pour valider la démo publique. Il peut se mettre en veille quand personne ne visite le site.

1. Créez un projet [Neon](https://console.neon.tech/) et une base PostgreSQL neuve. Dans la boîte Connect, choisissez la connexion directe avec TLS. Conservez la chaîne pour Render et pour la création du premier administrateur.
2. Créez un [dépôt GitHub privé](https://github.com/new) vide. Extrayez ce pack et ouvrez le dossier contenant app.py, Dockerfile et render.yaml dans VS Code. Depuis le terminal, exécutez les commandes suivantes, en remplaçant MON-COMPTE/ZIDLY par le chemin exact du dépôt créé.

```powershell
git init -b main
git add .
git commit -m "Préparer ZIDLY pour Render"
git remote add origin https://github.com/MON-COMPTE/ZIDLY.git
git push -u origin main
```

3. Dans [Render](https://dashboard.render.com/), ouvrez New → Blueprint. Connectez le dépôt privé et sélectionnez le fichier render.yaml. Collez la chaîne Neon dans DATABASE_URL. Render crée la clé de session et donne une URL HTTPS à ZIDLY. Configurez ZIDLY_CONTACT_EMAIL et ZIDLY_PRIVACY_URL dans les variables de service lorsque vos valeurs sont prêtes.
4. Depuis le dossier extrait, lancez INITIALISER_NEON.bat. Collez la même chaîne dans l’invite masquée et créez votre compte administrateur. Traitez DATABASE_URL comme un mot de passe et saisissez-la uniquement dans Render et dans l’invite prévue.
5. Ouvrez l’URL Render puis /ready. Vérifiez que /ready affiche {"status":"ok"}, connectez-vous comme administrateur, créez un commerce de test et ouvrez son QR sur un téléphone en données mobiles. Vérifiez le fonctionnement des comptes, des points et des récompenses et définissez la conservation des données avant toute utilisation réelle.

Ce parcours démarre sur une base neuve. Les données de la démo SQLite restent sur le PC. Pour exploiter le service en boutique, vérifiez les conditions de sauvegarde et le temps de réveil des offres retenues.

[Blueprint Render](https://render.com/docs/blueprints) · [Limites de Render gratuit](https://render.com/docs/free) · [Connexion Neon](https://neon.com/docs/connect/connect-from-any-app)
