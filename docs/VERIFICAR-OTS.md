<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# VERIFICAR-OTS
1. `sha256sum MANIFESTO.md` debe dar a233c6755917ff43449972e62b0619776c9273c81ab4a63743f43bd124b678c3.
2. `sha256sum paper/arkhe-v9.tar.gz` debe dar 7c536bf4b0f1913bb3370a4e9325087cd34de6e70d68f147c3a7d7a3ab3a008b.
3. `ots info ARCHIVO.ots` debe mostrar NO PendingAttestation para estar confirmado en Bitcoin.
4. Estado 2026-12-16: MANIFESTO y paper coinciden en hash pero siguen PendingAttestation en disco. forense/traceability.json.ots NO corresponde al archivo actual (fd9b1c1c vs c80d0352) tras regeneracion en c3ec7ad, no usar hasta re-sellar.
5. Sin nodo Bitcoin local, `ots verify` falla con Cookie file unusable. Verificar attestation con calendario publico o con ots upgrade + ots verify tras APRUEBO.
