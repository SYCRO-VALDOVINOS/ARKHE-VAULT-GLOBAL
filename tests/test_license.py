import solcx
def test_compilacion_licencia():
    solcx.install_solc('0.8.0')
    compiled = solcx.compile_files(['src/core/ArkheLicense.sol'], output_values=['abi', 'bin'], solc_version='0.8.0')
    assert 'src/core/ArkheLicense.sol:ArkheLicense' in compiled
