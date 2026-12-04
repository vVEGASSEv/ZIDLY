"""Fetch the pinned QR dependency when building or setting up locally."""
from pathlib import Path
from installer_scanner import download_library
root=Path(__file__).resolve().parent/'static'/'vendor'
root.mkdir(parents=True,exist_ok=True)
lib,lic=download_library()
(root/'html5-qrcode.min.js').write_bytes(lib)
if lic: (root/'html5-qrcode.LICENSE').write_bytes(lic)
print('Scanner QR prêt.')
