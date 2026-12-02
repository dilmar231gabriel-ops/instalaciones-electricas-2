import copy, json, hashlib, zipfile
from pathlib import Path
import pytest, ezdxf
from electrogrid_core.engine import solve
from electrogrid_core.pipeline import generate
PROJECT=Path(__file__).parents[1]/'examples/proyecto_rp_rs.json'
@pytest.fixture
def project(): return json.loads(PROJECT.read_text())
def test_propagacion(project):
    r=solve(project)['circuits']; assert r['RS01']['local_kw']==30
    assert r['RP01']['downstream_kw']==pytest.approx(r['RS01']['input_kw']+.3)
    assert r['RS01']['segments'][0]['p_kw']==30
    assert r['RP01']['input_kw']>r['RS01']['input_kw']
def test_relacion(project):
    project['circuits'][1]['transformer']['secondary_v']=220
    with pytest.raises(ValueError,match='Relación'): solve(project)
def test_sin_transformador(project):
    del project['circuits'][1]['transformer']
    with pytest.raises(ValueError,match='sin transformador'): solve(project)
def test_limite_declarado(project):
    project['circuits'][1]['transformer']['rated_kva']=10
    r=solve(project); assert any(c['state']=='EXCEDE' for c in r['checks']); assert r['normative_status']=='NO EVALUADO'
def test_nodo_duplicado(project):
    project['nodes'].append(copy.deepcopy(project['nodes'][0]))
    with pytest.raises(ValueError,match='duplicado'): solve(project)
def test_desconectada(project):
    project['segments'][3]['from']='B3';project['segments'][4]['from']='B2'
    with pytest.raises(ValueError): solve(project)
def test_crs(project):
    project['crs']='EPSG:4326'
    with pytest.raises(ValueError,match='CRS'): solve(project)
def test_datos_no_finitos(project):
    project['nodes'][0]['z']=float('nan')
    with pytest.raises(ValueError,match='Coordenada'): solve(project)
def test_carga_fuera(project):
    project['loads'][0]['node']='F'
    with pytest.raises(ValueError,match='Carga'): solve(project)
def test_entrega(tmp_path):
    out=tmp_path/'salida';generate(PROJECT,out)
    assert len(ezdxf.readfile(out/'CAD_GIS/network.dxf').modelspace().query('LINE'))==5
    assert len(ezdxf.readfile(out/'ESQUEMAS/unifilar_conceptual.dxf').modelspace().query('LINE'))==5
    with zipfile.ZipFile(out/'entregables.zip') as z: assert z.testzip() is None
    for line in (out/'SHA256SUMS.txt').read_text().splitlines():
        sha,name=line.split('  ',1); assert hashlib.sha256((out/name).read_bytes()).hexdigest()==sha
    with pytest.raises(FileExistsError): generate(PROJECT,out)
