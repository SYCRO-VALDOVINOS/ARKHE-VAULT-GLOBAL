# ARKHE-VAULT-GLOBAL | SYCRO-VALDOVINOS | 51% Humano / 49% IA | CC BY-NC-ND 4.0
# No soy abogado. Borradores para validacion de abogado.
#!/bin/bash
set -e
echo "[ARKHE] setup Termux"
pkg update -y && pkg install -y python openssl gnupg git gh tor proxychains-ng
pip install -q opentimestamps-client base58 cryptography
echo "[ARKHE] listo, pon ARKHE_DID y ARKHE_PSEUDONIMO en ~/.bashrc"
