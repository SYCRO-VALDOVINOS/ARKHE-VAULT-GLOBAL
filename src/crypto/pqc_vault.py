import oqs, base64
def encapsular_secreto(mensaje: str):
    kem = oqs.KeyEncapsulation("ML-KEM-768")
    public_key = kem.generate_keypair()
    ciphertext, shared_secret = kem.encap_secret(public_key)
    return {"ciphertext_pqc": base64.b64encode(ciphertext).decode(), "mensaje": base64.b64encode(mensaje.encode()).decode()}
