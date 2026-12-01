import sys
sys.path.append('src/crypto')
from pqc_vault import encapsular_secreto
def test_pqc():
    res = encapsular_secreto("ARKHE")
    assert res["ciphertext_pqc"] is not None
