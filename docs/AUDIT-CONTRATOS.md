<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# AUDIT-CONTRATOS - ArkheDAO.sol + ArkheLicense.sol + pqc_vault.py
## ArkheDAO.sol
- pragma ^0.8.0, autorHumano = msg.sender, sin eventos, sin reentrancy (sin payable).
- RIESGO V23: sin logica 51/49, votar sin anti-doble-voto, votar ID inexistente crea votos fantasma, centralizado en autorHumano, sin multisig/timelock.
- Fix: validar _id < totalPropuestas, un voto por address por propuesta, eventos PropuestaCreada/Voto/Ejecutada, multisig o timelock, implementar 51/49 real o quitar promesa del manifiesto.
## ArkheLicense.sol
- licensePrice 0.1 ether, comprarLicenciaComercial payable, evento LicenciaComprada, sin reentrancy.
- RIESGO V22: sin withdraw, fondos bloqueados para siempre. Sin reembolso sobrepago, sin revocar, sin expiracion, sin transfer owner.
- Fix: withdraw solo owner + reembolso exceso + revoke + expiry + transferOwnership, o usar OpenZeppelin Ownable/ReentrancyGuard.
## pqc_vault.py
- Usa ML-KEM-768 via liboqs [HECHO].
- RIESGO V24: encapsular_secreto retorna mensaje en base64 claro, no usa shared_secret para cifrar, descarta llave privada, no se puede decapsular. Sin ML-DSA.
- Fix: cifrar mensaje con shared_secret via AES-GCM, retornar nonce + ciphertext + public_key, guardar private_key o usar KEM persistente, anadir ML-DSA-65 para firma.
## Duplicacion V25
- legal/indautor/ = src/core/ y src/crypto/ duplicados. Elegir una fuente canonica, la otra debe ser symlink o generada, no copia manual.
## Deploy
- BLOQUEADO: no deployar hasta fix V22-V24 + APRUEBO + red + gas definidos. Hoy no hay evidencia de deploy.
