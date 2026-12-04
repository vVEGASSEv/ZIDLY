"""Initialize a fresh Neon database, then verify basic connectivity. Never saves URL."""
import getpass, os, sys
from urllib.parse import urlsplit

def main():
    url=getpass.getpass('Collez le lien PostgreSQL Neon (saisie masquée) : ').strip()
    if urlsplit(url).scheme not in ('postgresql','postgres') or not urlsplit(url).hostname:
        sys.exit('Lien PostgreSQL invalide. Copiez uniquement la chaîne de connexion.')
    os.environ['DATABASE_URL']=url
    try:
        import app
        app.init_db()
        with app.connection() as c:
            assert c.execute('SELECT 1').fetchone()[0]==1
            count=c.execute('SELECT COUNT(*) FROM users').fetchone()[0]
        print(f'Connexion Neon OK. Tables initialisées. Comptes présents : {count}.')
        if count==0:
            print('Créez votre premier administrateur (pas de compte démo).')
            email=input('Email administrateur : ').strip().lower()
            pw=getpass.getpass('Mot de passe (12 caractères minimum) : ')
            if '@' not in email or email.endswith('@demo.zidly.local') or not 12 <= len(pw) <= 1024 or pw!=getpass.getpass('Confirmez : '):
                sys.exit('Informations invalides. Relancez le test pour réessayer.')
            with app.connection() as c:
                c.execute('BEGIN IMMEDIATE')
                if c.execute('SELECT COUNT(*) FROM users').fetchone()[0]:
                    sys.exit('Base déjà initialisée par un autre processus.')
                c.execute('INSERT INTO users(name,email,password_hash,role,created_at) VALUES(?,?,?,?,?)',('Administrateur',email,app.hash_password(pw),'admin',app.now()))
                c.execute('COMMIT')
            print('Administrateur créé dans Neon.')
    except Exception as e:
        print('Échec du test :',type(e).__name__,file=sys.stderr)
        print('Vérifiez la connexion, les dépendances et les paramètres Neon. Ne partagez pas la chaîne de connexion.',file=sys.stderr)
        sys.exit(1)
if __name__=='__main__': main()
