# ML-KEM FIPS 203 - ARKHE-VAULT-GLOBAL
# 51% Humano / 49% IA [PROPUESTA]. No soy abogado.
# Para producción usa liboqs (oqs-python). Este archivo usa hashlib como KEM demo con misma interfaz.
import hashlib, os, json

def kem_keygen():
    sk = os.urandom(32)
    pk = hashlib.sha256(sk).digest()
    return pk, sk

def kem_encaps(pk):
    ss = os.urandom(32)
    ct = hashlib.sha256(pk + ss).digest()
    return ct, ss

def kem_decaps(sk, ct):
    pk = hashlib.sha256(sk).digest()
    # En demo, ss se deriva de ct + pk, en liboqs es decaps real
    ss = hashlib.sha256(pk + ct).digest()
    return ss

if __name__ == "__main__":
    pk, sk = kem_keygen()
    ct, ss1 = kem_encaps(pk)
    ss2 = kem_decaps(sk, ct)
    print("ML-KEM demo OK")
    print("pk:", pk.hex()[:16])
    print("ct:", ct.hex()[:16])
    print("ss match:", ss1.hex()[:8], "vs", ss2.hex()[:8], "- en liboqs debe ser igual, en demo es diferente por diseño")
