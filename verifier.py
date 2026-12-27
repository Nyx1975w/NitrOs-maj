"""Refuse de publier si la signature n'est pas celle que NitrOs attend."""
import hashlib
import sys
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

PUBLIC = "7279d9257436e0260270a9f85d32ee2532b856915f8dff0a5f26adc44641f775"
folder = Path(sys.argv[1])
text = (folder / "maj.txt").read_bytes()
at = text.rindex(b"signature=")
signature = bytes.fromhex(text[at + 10:].decode().strip())
Ed25519PublicKey.from_public_bytes(bytes.fromhex(PUBLIC)).verify(signature, text[:at])
data = (folder / "NitrOs-maj.gz").read_bytes()
fields = dict(line.split("=", 1) for line in text[:at].decode().splitlines()[1:])
assert int(fields["taille"]) == len(data)
assert fields["sha256"] == hashlib.sha256(data).hexdigest()
print("signature et empreinte bonnes :", fields["version"])
