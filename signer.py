"""Prepare une mise a jour a publier : `maj.txt` signe et `NitrOs-maj.gz`.

Usage : python3 scripts/signer.py CLE_PRIVEE.pem install.gz VERSION "Nouveautes" DOSSIER

Les deux fichiers du DOSSIER vont dans une nouvelle « release » GitHub. La cle
privee ne quitte jamais le PC de l'auteur (voir `src/online.rs`).
Il faut le module Python `cryptography`.
"""

import hashlib
import sys
from pathlib import Path

from cryptography.hazmat.primitives.serialization import load_pem_private_key

key, package, version, notes, folder = sys.argv[1:6]
data = Path(package).read_bytes()
folder = Path(folder)
folder.mkdir(parents=True, exist_ok=True)
text = (f"NITROS-MAJ 1\nversion={version}\nfichier=NitrOs-maj.gz\ntaille={len(data)}\n"
        f"sha256={hashlib.sha256(data).hexdigest()}\nnouveautes={' '.join(notes.split())}\n").encode()
private = load_pem_private_key(Path(key).read_bytes(), None)
(folder / "maj.txt").write_bytes(text + b"signature=" + private.sign(text).hex().encode() + b"\n")
(folder / "NitrOs-maj.gz").write_bytes(data)
print(f"{version} signee -> {folder}")
