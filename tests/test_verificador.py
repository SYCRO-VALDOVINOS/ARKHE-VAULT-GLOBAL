# Tests - ARKHE-VAULT-GLOBAL
# 51% Humano / 49% IA [PROPUESTA]
import hashlib, os, sys
sys.path.insert(0, ".")
from zkp_commitment import commit, verify_commit

def test_zkp():
    secreto = b"test-secreto"
    c, nonce = commit(secreto)
    assert verify_commit(c, secreto, nonce) == True
    assert verify_commit(c, b"otro", nonce) == False
    print("test_zkp OK")

def test_hash():
    h = hashlib.sha256(b"ARKHE").hexdigest()
    assert len(h) == 64
    print("test_hash OK")

if __name__ == "__main__":
    test_zkp()
    test_hash()
