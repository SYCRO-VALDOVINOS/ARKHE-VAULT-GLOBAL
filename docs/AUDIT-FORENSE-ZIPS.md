<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# AUDIT-FORENSE-ZIPS - ZIPs y traceability
## ZIPs
- FUNDING-ZIP: 00-OVERVIEW.md identico al versionado [HECHO].
- INDAUTOR-ZIP: ArkheDAO.sol identico al versionado [HECHO].
- IMPI-ZIP V26: SOLICITUD_MARCA.md en ZIP sin header, versionado con header tras b39c0a9. ZIP desactualizado, regenerar tras fixes.
- Regla: ZIP es snapshot, no fuente. Fuente canonica = carpeta versionada. Regenerar ZIPs solo tras APRUEBO y tras fixes de headers/DID.
## Traceability V27
- forense/traceability.json es la actual: 43/43 OK BAD 0 MISSING 0, timestamp 2026-12-01T20:41:27.
- paper/03-TRAZABILIDAD.json y docs/traceability.json son viejas: timestamp 19:37:33, 2 hashes distintos.
- Fix: eliminar paper/docs duplicados o regenerarlos desde forense, no mantener 3 copias divergentes.
- OTS: forense/traceability.json.ots NO corresponde a forense actual (fd9b1c1c vs c80d0352). No usar hasta re-sellar con APRUEBO.
## Secretos
- Sin .env, sin .env.example, sin private key en repo [HECHO].
- arkhe_orquestador.py lee ARKHE_DID y ARKHE_GPG_KEY de env. Verificar que GPG_KEY sea ID publico, no privada.
