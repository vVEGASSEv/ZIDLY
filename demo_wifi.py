"""Démarrage local sur réseau privé : ne pas exposer sur Internet."""
import os, socket
import uvicorn
from app import app, init_db
init_db()
s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
try:
 s.connect(('1.1.1.1',80))
 ip=s.getsockname()[0]
except OSError:
 ip=socket.gethostbyname(socket.gethostname())
finally: s.close()
port=int(os.getenv('ZIDLY_PORT','8000'))
os.environ['ZIDLY_PUBLIC_URL']=f'http://{ip}:{port}'
print('\nZIDLY DEMO WI-FI : http://'+ip+':'+str(port))
print('Assurez-vous que le téléphone utilise le MEME Wi-Fi.')
print('Ne pas utiliser ce mode sur un réseau public.\n')
uvicorn.run(app,host='0.0.0.0',port=port)
