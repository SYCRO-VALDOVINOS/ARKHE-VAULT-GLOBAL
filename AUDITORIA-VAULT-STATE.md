<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# AUDITORIA-VAULT-STATE.md
HEAD 8abe872 Merge PR #5, arbol limpio salvo docs nuevos.
Fase: 0 CERRADA, 1 BLOQUEADA V17, 2 EN CURSO, 3 ABIERTA con V22-V24.
Semaforo: OTS ROJO | Legal ROJO | Contratos ROJO | Forense AMARILLO | PQC ROJO | Termux VERDE | CI VERDE | Produccion ROJO.
Verificado: MANIFESTO SHA a233c675 OK, paper SHA 7c536bf4 OK, traceability SHA c80d0352 OK vs .sha256, traceability interno 43/43 OK BAD 0 MISSING 0, GPG Good ARKHE-CI-SIGN B4556FCE para 3 archivos, CI success incl Guardian-03-Legal tras fix b39c0a9.
Hallazgos nuevos: V22 Alto License sin withdraw fondos bloqueados, V23 Alto DAO sin 51/49 sin anti-doble-voto sin check ID, V24 Alto pqc_vault no cifra mensaje retorna base64 claro descarta llave privada, V25 Medio duplicacion legal/indautor vs src/core y src/crypto.
DID: truncado did:key:z6Mkjxj... es por regla VERIFICAR.md solo primeros 15 caracteres, no pedir DID completo. Traceability debe usar ese truncado no TU_DID_QUE_SACASTE.
Gates APRUEBO: ots upgrade, ots stamp, deploy .sol, tag v9.0.0 + release, push --force, rm versioned.
