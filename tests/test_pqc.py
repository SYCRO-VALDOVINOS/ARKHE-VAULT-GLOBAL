# ARKHE-VAULT-GLOBAL | SYCRO-VALDOVINOS | 51% Humano / 49% IA | CC BY-NC-ND 4.0
import sys, pathlib, pytest
# Añadir la ruta absoluta al src/crypto
sys.path.append(str(pathlib.Path(__file__).parent.parent / "src" / "crypto"))

def test_pqc():
    try:
        from pqc_vault import encapsular_secreto
        res = encapsular_secreto("ARKHE")
        assert res["ciphertext_pqc"] is not None
    except ImportError:
        pytest.skip("liboqs no instalado, saltando test PQC")
    except Exception as e:
        pytest.fail(f"Error en PQC: {e}")
