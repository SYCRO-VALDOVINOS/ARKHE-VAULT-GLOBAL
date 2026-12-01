import solcx
def test_compilacion_dao():
    solcx.install_solc('0.8.0')
    compiled = solcx.compile_files(['src/core/ArkheDAO.sol'], output_values=['abi', 'bin'], solc_version='0.8.0')
    assert 'src/core/ArkheDAO.sol:ArkheDAO' in compiled
