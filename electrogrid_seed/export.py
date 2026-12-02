import csv, json, math, re, zipfile, hashlib
from pathlib import Path
from xml.etree import ElementTree as ET
from pyproj import CRS, Transformer
import ezdxf

KINDS={'LP','RP','RS','LT'}
KML='http://www.opengis.net/kml/2.2'

def export(project, output):
    data=json.loads(Path(project).read_text(encoding='utf-8'))
    crs=CRS.from_user_input(data['crs'])
    if not crs.is_projected or any(abs(a.unit_conversion_factor-1)>1e-9 for a in crs.axis_info[:2]):
        raise ValueError('Se requiere un CRS proyectado en metros')
    to_geo=Transformer.from_crs(crs,4326,always_xy=True)
    nodes={}
    for n in data['nodes']:
        ident=n['id']
        if not re.fullmatch(r'[A-Za-z0-9_-]+',ident) or ident in nodes: raise ValueError('ID inválido o duplicado')
        xyz=tuple(float(n[k]) for k in ('e','n','z'))
        if not all(map(math.isfinite,xyz)): raise ValueError('Coordenada no finita')
        nodes[ident]=xyz
    segments=[]; seen=set()
    for s in data['segments']:
        if s['kind'] not in KINDS or s['from'] not in nodes or s['to'] not in nodes or s['from']==s['to'] or s['id'] in seen: raise ValueError('Tramo inválido')
        seen.add(s['id']); segments.append(s)
    if not nodes: raise ValueError('Sin nodos')
    out=Path(output); out.mkdir(parents=True,exist_ok=True)
    if any(out.iterdir()): raise ValueError('El directorio de salida debe estar vacío')
    (out/'project.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    (out/'crs.wkt').write_text(crs.to_wkt(),encoding='utf-8')
    def geo(p): return list(to_geo.transform(p[0],p[1]))
    with (out/'nodes.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['id','east_m','north_m','z_m','longitude','latitude']); w.writerows([i,*p,*geo(p)] for i,p in nodes.items())
    with (out/'terrain_points.xyz').open('w',encoding='utf-8') as f:
        for p in nodes.values(): f.write(' '.join(map(str,p))+'\n')
    with (out/'segments.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['id','kind','from','to','grid_horizontal_m','inclined_m']);
        for s in segments:
            a,b=nodes[s['from']],nodes[s['to']]; w.writerow([s['id'],s['kind'],s['from'],s['to'],math.hypot(a[0]-b[0],a[1]-b[1]),math.dist(a,b)])
    features=[]; doc=ezdxf.new('R2010'); doc.units=6; msp=doc.modelspace()
    for layer in sorted(KINDS|{'NODES','LABELS'}): doc.layers.new(layer)
    root=ET.Element('kml',xmlns=KML); kd=ET.SubElement(root,'Document')
    def placemark(name,kind,coords):
        p=ET.SubElement(kd,'Placemark'); ET.SubElement(p,'name').text=name; g=ET.SubElement(p,kind); ET.SubElement(g,'altitudeMode').text='clampToGround'; ET.SubElement(g,'coordinates').text=' '.join(','.join(map(str,c)) for c in coords)
    for i,p in nodes.items():
        g=geo(p); features.append({'type':'Feature','properties':{'id':i,'z_m':p[2]},'geometry':{'type':'Point','coordinates':g}})
        msp.add_point(p,dxfattribs={'layer':'NODES'}); msp.add_text(i,dxfattribs={'layer':'LABELS','height':2,'insert':p}); placemark(i,'Point',[g])
    for s in segments:
        a,b=nodes[s['from']],nodes[s['to']]; coords=[geo(a),geo(b)]; features.append({'type':'Feature','properties':s,'geometry':{'type':'LineString','coordinates':coords}}); msp.add_line(a,b,dxfattribs={'layer':s['kind']}); placemark(s['id'],'LineString',coords)
    (out/'network.geojson').write_text(json.dumps({'type':'FeatureCollection','features':features},ensure_ascii=False,indent=2),encoding='utf-8')
    ET.ElementTree(root).write(out/'network.kml',encoding='utf-8',xml_declaration=True)
    with zipfile.ZipFile(out/'network.kmz','w',zipfile.ZIP_DEFLATED) as z: z.write(out/'network.kml','doc.kml')
    doc.saveas(out/'network.dxf'); audit=ezdxf.readfile(out/'network.dxf').audit()
    if audit.errors: raise RuntimeError('DXF con errores de auditoría')
    (out/'README.txt').write_text('Geometrías preliminares. XYZ contiene nodos de ejemplo, no levantamiento continuo. Distancias horizontales en cuadrícula UTM, sin factor de escala terreno. KML/GeoJSON en WGS84 2D; z_m en atributos. DXF en CRS indicado por crs.wkt. No se ha probado importación en software comercial.\n',encoding='utf-8')
    (out/'SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in sorted(out.iterdir()) if p.is_file() and p.name!='SHA256SUMS.txt'),encoding='utf-8')
