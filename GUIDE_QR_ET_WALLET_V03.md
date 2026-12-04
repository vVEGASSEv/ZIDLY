# ZIDLY V0.3 — QR du restaurant et Wallets

## Ce qui fonctionne maintenant

1. Le propriétaire se connecte et ouvre **QR d’inscription** dans sa barre latérale.
2. Il imprime l’affiche ou télécharge son PNG unique par restaurant.
3. Le consommateur scanne, ouvre `/join/<slug>` et crée son compte. Une carte personnelle est créée dans la base SQLite.
4. Un consommateur déjà connecté peut rejoindre d’autres commerces sans se réinscrire. S’il possède déjà une carte, aucun doublon n’est créé.
5. Son QR personnel se trouve dans **Mes cartes**. Les points gagnés en caisse s’y actualisent instantanément sur le site.

## Démonstration sur le même PC

Lancez `installer_et_demarrer_windows.bat`, connectez-vous comme propriétaire `snack@demo.zidly.local` / `DemoZidly2026!`, puis ouvrez **QR d’inscription**. Le QR local pointe vers `http://127.0.0.1:8000/join/snack-atlas` et n'est accessible que depuis le PC.

## Démonstration téléphone et PC sur le même Wi-Fi

1. Fermez le serveur précédent (`Ctrl+C`).
2. Lancez `demarrer_demo_wifi_windows.bat` après la première installation.
3. L'adresse locale s'affiche, comme `http://192.168.1.22:8000`. Sur Windows, autorisez Python sur **réseau privé** seulement si le pare-feu le demande.
4. Sur le PC, ouvrez cette adresse, connectez-vous avec le compte propriétaire et retournez à **QR d’inscription** : il contiendra cette fois l'adresse Wi-Fi du PC.
5. Scannez le QR du magasin avec le téléphone connecté au même Wi-Fi. Inscrivez-vous avec **un compte de démonstration fictif**.

La connexion Wi-Fi locale n'est pas sécurisée par HTTPS. **Ne saisissez aucune vraie donnée personnelle**, ne faites pas ce test sur un Wi-Fi public et n'exposez pas ce logiciel directement sur Internet.

## Apple Wallet : activation officielle requise

Apple exige un **Pass Type ID**, un certificat de signature et une clé privée issus d'un compte Apple Developer. Le serveur peut alors générer et signer un fichier `.pkpass` lorsque ces variables d'environnement sont fournies :

- `ZIDLY_APPLE_PASS_TYPE_ID`
- `ZIDLY_APPLE_TEAM_ID`
- `ZIDLY_APPLE_CERT_FILE` (certificat PEM)
- `ZIDLY_APPLE_KEY_FILE` (clé privée PEM)
- `ZIDLY_APPLE_WWDR_FILE` (chaîne Apple WWDR PEM)
- `ZIDLY_APPLE_KEY_PASSWORD` (facultatif, si la clé est chiffrée)

OpenSSL doit être installé sur le serveur. **Sans ces identifiants, aucun vrai fichier Apple Wallet n'est émis.** L'ajout à Wallet est confirmé sur l'iPhone par l'utilisateur. La mise à jour automatique des points dans Wallet nécessitera un service PassKit de mise à jour / notifications push non encore réalisé ; les points dans l'espace ZIDLY restent à jour.

## Google Wallet : activation officielle requise

Google exige un **Issuer ID** autorisé, un compte de service Google Cloud et la validation de l'accès à l'émission en production. Fournir :

- `ZIDLY_PUBLIC_URL=https://votre-domaine-https.tld` (site réellement accessible publiquement)
- `ZIDLY_GOOGLE_ISSUER_ID`
- `ZIDLY_GOOGLE_SERVICE_ACCOUNT_FILE` (chemin **serveur** vers la clé privée JSON, jamais committée)
- `ZIDLY_GOOGLE_LOGO_URL` (facultatif, URL HTTPS publique d'image carrée ; par défaut `ZIDLY_PUBLIC_URL/static/zidly-wallet-logo.png`)

Une fois configuré, le bouton génère un **JWT signé** conduisant vers le flux officiel `pay.google.com/gp/v/save/`. En mode test Google, la carte peut être limitée aux testeurs autorisés et porter la mention « TEST ONLY ».

**Important :** la valeur des points envoyée à Google Wallet au moment de l'ajout est un instantané. La synchronisation automatique dans Google Wallet nécessitera ensuite des appels API d'actualisation, non encore implémentés.

## Limites de sécurité avant mise en production

V0.3 n'est **pas un service public**. Ajouter avant usage réel : hébergement HTTPS, e-mails vérifiés, protections anti-bot, réinitialisation de mot de passe, gestion du consentement/CNDP, vraie politique de sauvegarde, tests de charge et audit de sécurité. Les comptes et données de démonstration ne doivent pas être publiés.

## Tests
`python -m pytest -q`
