# ZIDLY – Activer Apple Wallet et Google Wallet

Cette modification n’installe **aucune carte officielle sans identifiants**. Elle permet aux comptes ZIDLY **et aux inscriptions express** d’employer les flux officiels dès que ZIDLY configure ses comptes émetteurs.

## Apple Wallet

1. Créer un compte Apple Developer, enregistrer un **Pass Type ID** et générer le certificat de signature Pass Type ID correspondant.
2. Convertir certificat, clé privée et certificat Apple WWDR au format PEM, installer `openssl` sur l’ordinateur/serveur.
3. Définir les variables côté serveur, jamais en JavaScript public :
   - `ZIDLY_APPLE_PASS_TYPE_ID`
   - `ZIDLY_APPLE_TEAM_ID`
   - `ZIDLY_APPLE_CERT_FILE`
   - `ZIDLY_APPLE_KEY_FILE`
   - `ZIDLY_APPLE_WWDR_FILE`
   - éventuellement `ZIDLY_APPLE_KEY_PASSWORD`
4. Redémarrer le serveur, ouvrir sa carte sur iPhone et choisir **Ajouter à Apple Wallet**. Le serveur génère un `.pkpass` signé et Safari propose l’ajout après validation.

Documentation : https://developer.apple.com/help/account/capabilities/create-wallet-identifiers-and-certificates

## Google Wallet

1. Créer un compte émetteur dans la Google Pay & Wallet console, activer l’API Google Wallet dans Google Cloud et autoriser un compte de service.
2. Définir ces variables **uniquement sur le serveur** :
   - `ZIDLY_PUBLIC_URL=https://votre-domaine.fr` (site réel accessible en HTTPS)
   - `ZIDLY_GOOGLE_ISSUER_ID`
   - `ZIDLY_GOOGLE_SERVICE_ACCOUNT_FILE` (chemin vers clé JSON, hors du dépôt Git)
   - éventuellement `ZIDLY_GOOGLE_LOGO_URL` (URL HTTPS publique)
3. Redémarrer, ouvrir la carte sur Android et choisir **Ajouter à Google Wallet**.

Les nouveaux comptes émetteurs sont en mode test et ne peuvent émettre qu’aux testeurs autorisés jusqu’à approbation.

Documentation : https://developers.google.com/wallet/retail/loyalty-cards/getting-started/issuer-onboarding

## Limites actuelles

- Le Wallet doit être ajouté par l’utilisateur et l’ajout initial nécessite une connexion pour le parcours QR habituel.
- Les points sont à jour sur ZIDLY ; les mises à jour automatiques des cartes installées nécessitent encore l’API Google Wallet et le service web de mise à jour Apple/APNs.
- L’application locale HTTP sur le réseau privé convient pour tester les QR, **pas pour publier le service ou exposer des secrets**.
- Ne jamais envoyer vos clés/certificats privés dans la conversation, ni les copier dans `static/` ou un dépôt public.
