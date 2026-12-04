"""Sauvegarde SQLite cohérente, y compris pendant l'utilisation (API backup)."""
from pathlib import Path
from datetime import datetime,timezone
import os, sqlite3, sys
if os.getenv('DATABASE_URL'):
    sys.exit('Base PostgreSQL distante : utilisez une sauvegarde Neon ou pg_dump sécurisé, pas ce script SQLite.')
root=Path(__file__).resolve().parent
source=Path(os.getenv('ZIDLY_DB_PATH',str(root/'instance'/'zidly.sqlite3')))
if not source.is_file(): sys.exit('Base introuvable : '+str(source))
folder=Path(os.getenv('ZIDLY_BACKUP_DIR',str(root/'backups')));folder.mkdir(parents=True,exist_ok=True)
target=folder/('zidly-'+datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S-%f')+'.sqlite3')
with sqlite3.connect(source) as src, sqlite3.connect(target) as dst:
    src.backup(dst)
    if dst.execute('PRAGMA integrity_check').fetchone()[0]!='ok':sys.exit('Sauvegarde invalide.')
try: target.chmod(0o600)
except OSError: pass
print('Sauvegarde :',target)
