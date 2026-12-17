<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
> ⚠️ **v9 contiene sobreclaims documentados en [ERRATA-v9.md](ERRATA-v9.md).**
> v9.1 en construcción con implementación real de PQC.
> Ver [CLAIMS-MATRIX.md](CLAIMS-MATRIX.md) para el estado verificable actual.

# ARKHE-VAULT-GLOBAL

**Prototipo experimental de integridad y trazabilidad de archivos.**

Este repositorio reúne scripts y artefactos para registrar hashes, generar un manifiesto y explorar firmas OpenPGP, OpenTimestamps y criptografía poscuántica. Las capacidades no forman un servicio de certificación y varias partes siguen incompletas.

> **Estado C2:** revisión de afirmaciones en curso. El repositorio es público, pero no promocionar capacidades legales, de autoría, PQC ni de producción antes de cerrar la revisión y validar evidencia reproducible.

## Alcance actual

| Componente | Evidencia | Estado y límite |
|---|---|---|
| Manifiesto/hash | `forense/traceability.json`, `.sha256`, `arkhe_vault/verificador.py` | Compara hashes de los archivos listados; no prueba identidad, autoría ni fecha legal. |
| Firmas | Archivos `.sig`; instrucciones en [docs/VERIFICAR-FIRMAS.md](docs/VERIFICAR-FIRMAS.md) | OpenPGP detached con paquete EdDSA observado. La clave pública no está versionada; no afirmar identidad verificada hasta validar la clave por canal independiente. |
| OpenTimestamps | Archivos `.ots`; instrucciones en [docs/VERIFICAR-OTS.md](docs/VERIFICAR-OTS.md) | Hay proofs en el repo; su estado actual debe comprobarse. No afirmar confirmación Bitcoin sin verificación exitosa del proof correspondiente. |
| PQC | `ml-kem.py`, `ml-dsa.py`, `src/crypto/pqc_vault.py` | Los dos scripts raíz son demos hash/HMAC, no FIPS 203/204. `pqc_vault.py` invoca liboqs ML-KEM-768 pero no cifra el mensaje ni ofrece flujo de descifrado. No es para datos sensibles. |
| Compromiso hash | `zkp_commitment.py` | Demo de commitment hash; no es una prueba de conocimiento cero. |
| Contratos | `src/core/ArkheDAO.sol`, `ArkheLicense.sol` | Prototipos no desplegados y no auditados externamente; no implementan gobernanza 51/49 efectiva. |
| Pruebas | `tests/` | Cobertura experimental. Consulta CI y ejecuta la suite en un entorno con dependencias instaladas; un test aislado no valida el sistema completo. |

Consulta la [matriz de claims](CLAIMS-MATRIX.md) para el inventario de afirmaciones, evidencia, estado y acciones.

## Verificación

Las guías explican qué puede comprobar cada herramienta y qué no:

- [Hashes, firma y límites de verificación](docs/VERIFICAR.md)
- [Firmas OpenPGP](docs/VERIFICAR-FIRMAS.md)
- [Pruebas OpenTimestamps](docs/VERIFICAR-OTS.md)

No hay una clave pública ARKHE-CI-SIGN en el repositorio. No confíes en una clave importada sin comparar su fingerprint por un canal independiente. Los archivos `.sig` y `.ots` existentes pueden referirse a bytes de una versión anterior.

## Qué es y qué no es ARKHE

**Es:** un repositorio público con prototipos y material de investigación sobre integridad, trazabilidad y atribución humano-IA.

**No es:** asesoría legal; una autoridad certificadora o notario; una prueba automática de autoría o identidad civil; una garantía de admisibilidad ante un tribunal; una plataforma de anonimato; una implementación PQC completa; una DAO operativa; ni evidencia de que una empresa, marca o registro legal esté constituido.

Hashes y timestamps pueden apoyar una revisión técnica de integridad y existencia de datos, si se verifican correctamente. No determinan por sí solos quién creó una obra, quién posee derechos ni qué valor jurídico tendrá la evidencia. La aceptación y efecto legal dependen de la jurisdicción y de las autoridades competentes.

**Aviso:** este repositorio y sus documentos no son asesoría legal ni certificación judicial. No prometen registro, autoría, titularidad, protección absoluta, éxito procesal ni validez en tribunales. Consulta a un profesional del derecho para decisiones legales.

## Gobernanza propuesta

“51% Humano / 49% IA” es una propuesta conceptual de gobernanza del proyecto. No es una métrica calculada, una regla aplicada por los contratos ni una conclusión legal de coautoría. Consulta [GOVERNANCE.md](GOVERNANCE.md).

## Licencia y documentación

La licencia indicada en este repositorio es CC BY-NC-ND 4.0. Verifica [`LICENSE`](LICENSE) y las licencias aplicables a dependencias o materiales de terceros antes de reutilizar contenido.

- [Diagnóstico estratégico](ESTRATEGIA-DIAGNOSTICO.md)
- [Roadmap](ROADMAP.md)
- [Aviso legal / límites](docs/LEGAL-BERNA.md)

Los cambios documentales de esta revisión alteran los hashes registrados en `forense/traceability.json`; las firmas, proofs y manifiestos no se han regenerado. No deben tratarse como una nueva versión sellada hasta completar y aprobar esa renovación.
