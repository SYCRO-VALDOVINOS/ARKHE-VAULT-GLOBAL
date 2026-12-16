#!/usr/bin/env python3
# ARKHE-VAULT-GLOBAL | SYCRO-VALDOVINOS | 51% Humano / 49% IA | CC BY-NC-ND 4.0
import os, sys, json, hashlib, subprocess, datetime, pathlib, re
HEADER_MD_EXACT = "<!-- ARKHE-VAULT-GLOBAL | CC BY-NC-ND 4.0 | 51% Humano / 49% IA -->"
EXCLUDE_PARTS = {".git", "__pycache__", "node_modules", ".cache"}
EXCLUDE_FILES = {"forense/traceability.json", "forense/reporte.md"}
EXCLUDE_SUFFIXES = {".ots", ".sig", ".sha256", ".zip", ".gz"}
TOKEN_RE = re.compile(r"(ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9\-]{20,}|SEED_HEX\s*=\s*[\"'][0-9a-fA-F]{32,}[\"'])")
def log(m): print(f"[ARKHE] {m}")
def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(8192), b""): h.update(c)
    return h.hexdigest()
def main():
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("--dir", default="."); ap.add_argument("--out", default="./forense"); a = ap.parse_args()
    root = pathlib.Path(a.dir).resolve(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    try:
        listed = subprocess.check_output(["git", "ls-files"], cwd=str(root), text=True).splitlines()
    except Exception:
        listed = [str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()]
    files_all = []
    for rel in listed:
        if rel in EXCLUDE_FILES: continue
        p = root / rel
        if not p.is_file(): continue
        if any(x in p.parts for x in EXCLUDE_PARTS): continue
        if p.suffix.lower() in EXCLUDE_SUFFIXES: continue
        files_all.append(p)
    hits = []
    for p in files_all:
        try: t = p.read_text(errors="ignore")
        except Exception: continue
        if TOKEN_RE.search(t): hits.append(str(p.relative_to(root)))
    if hits:
        print("LIMPIA ANTES DE FIRMAR:")
        for h in hits: print(" !", h)
        sys.exit(2)
    for p in files_all:
        if p.suffix.lower() in [".py", ".js", ".sh"]:
            t = p.read_text(errors="ignore")
            if "ARKHE-VAULT-GLOBAL" not in t: log(f"HEADER-FALTANTE sin escribir: {p.relative_to(root)}")
        if p.suffix.lower() == ".md":
            lines = p.read_text(errors="ignore").splitlines()
            if not lines or lines[0] != HEADER_MD_EXACT: log(f"HEADER-MD-NO-EXACTO sin escribir: {p.relative_to(root)}")
    pseudo = os.environ.get("ARKHE_PSEUDONIMO", "ARKHE-VALDOVINOS")
    did = "did:key:z6Mkjxj..."
    files = []
    for p in sorted(files_all, key=lambda x: str(x.relative_to(root))):
        h = sha256_file(p)
        import secrets
        nonce = secrets.token_hex(32)
        com = hashlib.sha256(f"{nonce}:{h}:{pseudo}".encode()).hexdigest()
        files.append({"path": str(p.relative_to(root)), "sha256": h, "bytes": p.stat().st_size, "commitment": {"commitment": com, "nonce": nonce}})
    trace = {"proyecto": "ARKHE-VAULT-GLOBAL", "org": "SYCRO-VALDOVINOS", "seudonimo": pseudo, "did": did, "gobernanza": "51% Humano / 49% IA", "licencia": "CC BY-NC-ND 4.0", "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "total_archivos": len(files), "archivos": files}
    (out / "traceability.json").write_text(json.dumps(trace, indent=2, ensure_ascii=False))
    gpg = os.environ.get("ARKHE_GPG_KEY", "")
    if gpg:
        r = subprocess.run(["gpg", "--batch", "--yes", "--pinentry-mode", "loopback", "--detach-sign", "-u", gpg, "-o", str(out / "traceability.json.sig"), str(out / "traceability.json")], capture_output=True, text=True)
        log(f"GPG: {'OK' if r.returncode==0 else 'FALLO '+r.stderr[:200]}")
    md = f"# Reporte Forense\n\n- Fecha: {trace['timestamp_utc']}\n- Seudonimo: {pseudo}\n- Archivos: {len(files)}\n\n"
    md = HEADER_MD_EXACT + "\n" + md
    for f in files: md += f"- `{f['sha256']}` {f['path']}\n"
    (out / "reporte.md").write_text(md)
    log(f"Listo: {out}/traceability.json total={len(files)}")
if __name__ == "__main__": main()
