# ARKHE-VAULT-GLOBAL | SYCRO-VALDOVINOS | 51% Humano / 49% IA | CC BY-NC-ND 4.0
import sys, pytest

if sys.platform == "android":
    pytest.skip("py-solc-x no soporta Android, se prueba en CI (Linux)", allow_module_level=True)

import solcx

def test_compilacion():
    solcx.install_solc('0.8.0')
    compiled = solcx.compile_files(
        ['src/core/ArkheDAO.sol', 'src/core/ArkheLicense.sol'],
        output_values=['abi', 'bin'],
        solc_version='0.8.0'
    )
    assert len(compiled) == 2
