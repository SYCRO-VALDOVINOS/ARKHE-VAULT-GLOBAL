<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->
# AUDIT-ORQUESTADOR - arkhe_orquestador.py
## V30 Alto - Muta evidencia
- Loop: si .py/.js/.sh no contiene ARKHE-VAULT-GLOBAL, hace write_text(HEADER_PY + t).
- Un generador de trazabilidad debe ser solo lectura. Mutar cambia hashes y rompe OTS.
- Fix: quitar write_text, solo reportar archivos sin header en un reporte, no modificarlos.
## V31 Medio - ZKP no es ZKP
- zkp = sha256(nonce:hash:pseudo), nonce en claro en traceability.
- Es compromiso hash, no prueba ZK. Renombrar a commitment, quitar etiqueta zkp o implementar prueba real.
- Fix: campo zkp -> commitment, documentar que es compromiso hash recomputable.
## GPG_KEY
- ARKHE_GPG_KEY es -u identificador, no llave privada [HECHO].
- Fix: documentar en README que es ID, no pegar llave privada en env.
## Reporte
- docs/index.md es reporte viejo 34 archivos, no homepage. Fix: generar index.html real, mover reporte a docs/REPORTE-FORENSE-2026-12-01.md.
