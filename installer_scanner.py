"""Correctif scanner ZIDLY V0.4 / V1.0. Exécuter depuis le dossier de app.py."""
from pathlib import Path
from datetime import datetime
import re
import urllib.request
import tarfile
import io
import shutil
import sys

SCANNER = r'''/* ZIDLY — Lecture QR locale, sans dépendance à BarcodeDetector. */
(() => {
  const form = document.getElementById('cashier-scan-form');
  if (!form) return;
  const input = document.getElementById('scan-raw-code');
  const start = document.getElementById('start-qr-camera');
  const stop = document.getElementById('stop-qr-camera');
  const area = document.getElementById('camera-scanner');
  const status = document.getElementById('scan-camera-status');
  const file = document.getElementById('zidly-qr-file');
  const select = document.getElementById('zidly-camera-choice');
  const reader = document.getElementById('zidly-qr-reader');
  let qr = null, busy = false, running = false, accepted = false;
  const message = text => { area.hidden = false; status.textContent = text; };
  function controls() {
    start.disabled = busy || running;
    stop.disabled = busy;
    file.disabled = busy || running;
    select.disabled = busy || running;
  }
  function engine() {
    if (!window.Html5Qrcode) throw new Error('Bibliothèque QR indisponible. Réinstallez le correctif.');
    if (!qr) qr = new Html5Qrcode('zidly-qr-reader', {
      formatsToSupport: [Html5QrcodeSupportedFormats.QR_CODE],
      useBarCodeDetectorIfSupported: false, verbose: false
    });
    return qr;
  }
  async function close(hide = true) {
    if (running && qr) { await qr.stop(); running = false; }
    if (qr) { qr.clear(); qr = null; }
    if (hide) area.hidden = true;
    controls();
  }
  function valid(text) {
    const code = String(text || '').trim().toUpperCase();
    return /^ZDL-[A-Z0-9-]{8,48}$/.test(code) ? code : null;
  }
  async function identify(code) {
    if (accepted) return;
    accepted = true; busy = true; controls();
    message('Carte reconnue. Identification…');
    try { await close(false); }
    catch (err) { console.warn('ZIDLY : fermeture caméra', err); }
    input.value = code;
    form.requestSubmit();
  }
  function explain(err) {
    const detail = String(err?.message || err || 'Erreur inconnue');
    if (/NotAllowed|Permission|denied/i.test(detail)) return 'Autorisez la caméra dans les paramètres du navigateur et de Windows.';
    if (/NotFound|DevicesNotFound/i.test(detail)) return 'Aucune caméra disponible. Vérifiez votre webcam.';
    if (/NotReadable|TrackStart/i.test(detail)) return 'Caméra occupée ou inaccessible. Fermez les autres applications vidéo.';
    return 'Impossible de lire le QR : ' + detail;
  }
  start.addEventListener('click', async () => {
    if (busy || running || accepted) return;
    if (!window.isSecureContext || !navigator.mediaDevices?.getUserMedia) {
      message('Caméra bloquée : utilisez localhost sur le PC ou HTTPS sur le téléphone. Vous pouvez aussi importer une image QR.'); return;
    }
    busy = true; controls(); message('Ouverture de la caméra…');
    let pending = null;
    try {
      const scanner = engine();
      const camera = select.value || { facingMode: 'environment' };
      await scanner.start(camera, { fps: 10, qrbox: (w,h) => { const n = Math.floor(Math.min(w,h)*0.8); return {width:n,height:n}; } }, text => {
        if (accepted) return;
        const code = valid(text);
        if (!code) { message('QR détecté, mais ce n’est pas une carte personnelle ZIDLY.'); return; }
        if (!running) { pending = code; return; }
        void identify(code);
      }, () => {});
      running = true; busy = false; controls();
      if (pending) { await identify(pending); return; }
      message('Présentez le QR personnel du client.');
      try {
        const cameras = await navigator.mediaDevices.enumerateDevices();
        const chosen = select.value;
        select.replaceChildren(new Option('Caméra automatique', ''));
        cameras.filter(c => c.kind === 'videoinput').forEach((c,i) => select.add(new Option(c.label || 'Caméra '+(i+1), c.deviceId)));
        select.value = chosen; controls();
      } catch (_) {}
    } catch (err) {
      busy = false; try { await close(false); } catch (_) {} controls(); message(explain(err));
    }
  });
  stop.addEventListener('click', async () => {
    if (busy) return;
    busy = true; controls();
    try { await close(); } catch (err) { message(explain(err)); }
    finally { busy = false; controls(); }
  });
  file.addEventListener('change', async () => {
    const image = file.files?.[0]; file.value = '';
    if (!image || busy || running || accepted) return;
    busy = true; controls(); message('Lecture de l’image…');
    try {
      const text = await engine().scanFile(image, false);
      const code = valid(text);
      if (!code) throw new Error('Ce QR ne correspond pas à une carte personnelle ZIDLY.');
      await identify(code);
    } catch (err) {
      try { await close(false); } catch (_) {} message(explain(err));
    } finally { if (!accepted) { busy = false; controls(); } }
  });
  window.addEventListener('pagehide', () => {
    reader.querySelectorAll('video').forEach(v => v.srcObject?.getTracks?.().forEach(t => t.stop()));
  });
})();
'''

LIB = '/static/vendor/html5-qrcode.min.js'

def update_template(source):
    required = ['cashier-scan-form', 'scan-raw-code', 'start-qr-camera', 'stop-qr-camera', 'camera-scanner', 'scan-camera-status']
    if not all(x in source for x in required):
        raise ValueError('Ce modèle de caisse ne correspond pas à ZIDLY V0.4/V1.0.')
    source = re.sub(r'<script\b[^>]*src=["\']/static/(?:scanner\.js|vendor/html5-qrcode\.min\.js)(?:\?[^"\']*)?["\'][^>]*>\s*</script>\s*', '', source)
    if 'id="zidly-qr-reader"' not in source:
        source, count = re.subn(r'<video\b[^>]*id="cashier-camera-video"[^>]*>\s*</video>', '<div id="zidly-qr-reader" style="width:100%;max-width:620px;min-height:40px"></div>', source)
        if count != 1: raise ValueError('Zone caméra introuvable : aucune modification effectuée.')
        marker = '<div class="camera-scanner" id="camera-scanner"'
        controls = '<div style="display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin:12px 0"><label>Caméra <select id="zidly-camera-choice"><option value="">Caméra automatique</option></select></label><label>Importer un QR en image <input id="zidly-qr-file" type="file" accept="image/*"></label></div>\n  '
        if marker not in source: raise ValueError('Zone scanner introuvable.')
        source = source.replace(marker, controls+marker, 1)
    i = source.rfind('{% endblock %}')
    if i == -1: raise ValueError('Fin du modèle introuvable.')
    return source[:i] + f'<script src="{LIB}" defer></script>\n<script src="/static/scanner.js?v=qrfix1" defer></script>\n' + source[i:]

def download_library():
    url = 'https://registry.npmjs.org/html5-qrcode/-/html5-qrcode-2.3.8.tgz'
    with urllib.request.urlopen(url, timeout=40) as r:
        data = r.read(5_000_001)
    if len(data)>5_000_000: raise ValueError('Archive trop volumineuse.')
    with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as archive:
        lib = archive.extractfile('package/html5-qrcode.min.js').read()
        if len(lib)<100_000 or b'Html5Qrcode' not in lib: raise ValueError('Bibliothèque inattendue.')
        licenses = [m for m in archive.getmembers() if m.isfile() and m.name.upper().startswith('PACKAGE/LICENSE')]
        license_data = archive.extractfile(licenses[0]).read() if licenses else None
    return lib, license_data

def main():
    root = Path.cwd()
    template = root/'templates'/'cashier.html'
    scanner = root/'static'/'scanner.js'
    if not (root/'app.py').is_file() or not template.is_file() or not scanner.is_file():
        raise ValueError('Ouvrez PowerShell dans le dossier ZIDLY contenant app.py, templates et static.')
    html = update_template(template.read_text(encoding='utf-8'))
    print('Téléchargement de html5-qrcode 2.3.8 depuis npm…')
    lib, license_data = download_library()
    backup = root/('sauvegarde_scanner_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
    backup.mkdir(); shutil.copy2(template, backup/'cashier.html'); shutil.copy2(scanner, backup/'scanner.js')
    vendor = root/'static'/'vendor'; vendor.mkdir(exist_ok=True)
    (vendor/'html5-qrcode.min.js').write_bytes(lib)
    if license_data: (vendor/'html5-qrcode.LICENSE').write_bytes(license_data)
    try:
        scanner.write_text(SCANNER, encoding='utf-8'); template.write_text(html, encoding='utf-8')
    except Exception:
        shutil.copy2(backup/'cashier.html', template); shutil.copy2(backup/'scanner.js', scanner); raise
    print('Correctif installé. Sauvegarde :', backup)
    print('Relancez ZIDLY puis actualisez la page caisse avec Ctrl+F5.')

if __name__ == '__main__':
    try: main()
    except Exception as err:
        print('ERREUR :', err, file=sys.stderr); sys.exit(1)
