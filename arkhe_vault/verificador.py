# ARKHE-VAULT-GLOBAL | SYCRO-VALDOVINOS | 51% Humano / 49% IA | CC BY-NC-ND 4.0
# No soy abogado. Borradores para validacion de abogado.
import json, hashlib, pathlib, sys, argparse
ap = argparse.ArgumentParser()
ap.add_argument("--trace", default="forense/traceability.json")
a = ap.parse_args()
tr = json.loads(pathlib.Path(a.trace).read_text())
ok = True
for f in tr["archivos"]:
    p = pathlib.Path(f["path"])
    if not p.exists():
        print(f"FALTA {p}")
        ok = False
        continue
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    if h != f["sha256"]:
        print(f"MISMATCH {p}")
        ok = False
print("VERIFICADO OK" if ok else "VERIFICACION FALLIDA")
sys.exit(0 if ok else 1)
