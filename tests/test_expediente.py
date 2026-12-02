from pathlib import Path
from generar import expediente, cargas, ROOT
import zipfile, pytest

def test_modelos_expediente(tmp_path):
    salida=tmp_path/'demo'; expediente(ROOT/'examples/proyecto_rp_rs.json',salida)
    for t in ['RP','RS','SED']:
        assert len(list((salida/'BORRADORES_EXPEDIENTE'/t).glob('Vol_*.md')))==8
    with zipfile.ZipFile(salida/'expediente_borrador.zip') as z:assert z.testzip() is None

def test_cargas_demo():
    r=cargas(ROOT/'examples/cuadro_cargas_demo.csv',220)
    assert r['p_kw']==pytest.approx(14.7)
    assert r['corrientes']['neutro_a']==pytest.approx(0,abs=1e-10)
