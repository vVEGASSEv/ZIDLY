# ZIDLY 1.1.0

- Accueil commercial avec adresse de contact configurable et scénario de démonstration.
- Répertoire clients filtrable et paginé par commerce. Écran de personnalisation corrigé.
- Scanner QR fourni avec sa licence Apache 2.0. La lecture d’une image fonctionne sans téléchargement complémentaire.
- Connexions PostgreSQL réutilisées, opérations bloquantes exécutées dans les threads du serveur et portefeuille chargé en deux requêtes. Index ajoutés pour les consultations courantes.
- Formulaires bornés, limitation des connexions partagée par la base, en-têtes de navigateur renforcés et contrôle d’accès au domaine en production.
- Requête de statistiques adaptée à PostgreSQL, changements de mot de passe atomiques et points vérifiés sous concurrence.
- Configuration Docker, guide de déploiement Render/Neon et contrôle PostgreSQL reproductible.

La mise à jour ajoute les index et la table de limitation au démarrage. Sauvegardez la base avant toute mise à jour d’un environnement existant. Déployez et testez la configuration cible avant d’ouvrir les inscriptions.
