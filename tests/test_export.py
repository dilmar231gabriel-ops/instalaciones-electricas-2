import json, zipfile, csv
from pathlib import Path
from xml.etree import ElementTree as ET
import ezdxf
from pyproj import Transformer
from electrogrid_seed.export import export

def test_demo(tmp_path):
    export(Path(__file__).parents[1]/'examples/proyecto.json',tmp_path)
    assert len(json.loads((tmp_path/'network.geojson').read_text())['features'])==7
    assert len(ezdxf.readfile(tmp_path/'network.dxf').modelspace().query('LINE'))==3
    assert ET.parse(tmp_path/'network.kml').getroot().tag.endswith('kml')
    with zipfile.ZipFile(tmp_path/'network.kmz') as z: assert z.testzip() is None
    with (tmp_path/'nodes.csv').open() as f: n=next(csv.DictReader(f))
    e,y=Transformer.from_crs(4326,32719,always_xy=True).transform(float(n['longitude']),float(n['latitude']))
    assert abs(e-float(n['east_m']))<1e-5 and abs(y-float(n['north_m']))<1e-5
