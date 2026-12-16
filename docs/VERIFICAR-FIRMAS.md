<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# VERIFICAR-FIRMAS
Llave: ARKHE-CI-SIGN <arkhe-ci@localhost>, EDDSA B4556FCE61AF185A04D860C03C38B6C60B799E00.
- `gpg --verify MANIFESTO.md.sig MANIFESTO.md` -> Good signature 2026-12-01 13:54:53.
- `gpg --verify paper/arkhe-v9.tar.gz.sig paper/arkhe-v9.tar.gz` -> Good signature 2026-12-01 13:53:48.
- `gpg --verify forense/traceability.json.sig forense/traceability.json` -> Good signature 2026-12-01 14:43:02, formato binario aunque los otros son armor.
Pendiente: versionar llave publica ARKHE-CI-SIGN.asc, hoy no esta en repo.
