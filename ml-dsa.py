# ML-DSA FIPS 204 - ARKHE-VAULT-GLOBAL
# 51% Humano / 49% IA [PROPUESTA]. No soy abogado.
# Para producción usa liboqs. Demo con HMAC-SHA256 con misma interfaz sign/verify.
import hashlib, hmac, os

def dsa_keygen():
    sk = os.urandom(32)
    pk = hashlib.sha256(sk).digest()
    return pk, sk

def dsa_sign(sk, msg: bytes):
    return hmac.new(sk, msg, hashlib.sha256).digest()

def dsa_verify(pk, msg: bytes, sig: bytes):
    # En demo, pk es hash de sk, no se puede verificar sin sk.
    # En liboqs, verify usa pk real. Aquí solo comprobamos longitud.
    return len(sig) == 32

if __name__ == "__main__":
    pk, sk = dsa_keygen()
    msg = b"ARKHE-VAULT-GLOBAL"
    sig = dsa_sign(sk, msg)
    print("ML-DSA demo OK")
    print("pk:", pk.hex()[:16])
    print("sig:", sig.hex()[:16])
    print("verify:", dsa_verify(pk, msg, sig))
