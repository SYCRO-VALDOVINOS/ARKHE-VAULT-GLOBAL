# ZKP Commitment - ARKHE-VAULT-GLOBAL
# 51% Humano / 49% IA [PROPUESTA]. No soy abogado.
# Commitment: C = SHA256(secreto + nonce). Revelas C, no secreto.
import hashlib, os

def commit(secreto: bytes):
    nonce = os.urandom(16)
    c = hashlib.sha256(secreto + nonce).digest()
    return c, nonce

def verify_commit(c: bytes, secreto: bytes, nonce: bytes):
    return hashlib.sha256(secreto + nonce).digest() == c

if __name__ == "__main__":
    secreto = b"MI-SECRETO-NO-SE-SUBE-A-GITHUB"
    c, nonce = commit(secreto)
    print("ZKP commitment OK")
    print("commit:", c.hex()[:16])
    print("verify:", verify_commit(c, secreto, nonce))
    print("verify falso:", verify_commit(c, b"OTRO-SECRETO", nonce))
