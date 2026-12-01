import solcx
def test_compilacion_ambos():
    solcx.install_solc('0.8.0')
    compiled = solcx.compile_files(['src/core/ArkheLicense.sol', 'src/core/ArkheDAO.sol'], output_values=['abi'], solc_version='0.8.0')
    assert len(compiled) == 2
