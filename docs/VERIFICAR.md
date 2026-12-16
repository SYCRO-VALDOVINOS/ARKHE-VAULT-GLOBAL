<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# Como verificar ARKHE-VAULT-GLOBAL sin llave privada
51% Humano / 49% IA [PROPUESTA]. No soy abogado.

1. Verificar firma GPG:
gpg --verify forense/traceability.json.sig forense/traceability.json
Debe decir Good signature con ARKHE-CI-SIGN.

2. Verificar hash:
sha256sum -c forense/traceability.json.sha256
Debe decir OK.

3. Verificar OTS en Bitcoin:
ots verify forense/traceability.json.ots
Debe decir Success. Si dice Pending, aun no esta confirmado, no usar como prueba.

4. Verificar que no hay secretos:
gitleaks detect --source . --config .gitleaks.toml
Debe decir no leaks found. Tu DID es publico, no es secreto.

Reglas: Nunca pidas llave privada. Nunca pegues DID completo, solo primeros 15 caracteres. Nunca subas INE, selfie, email personal.
