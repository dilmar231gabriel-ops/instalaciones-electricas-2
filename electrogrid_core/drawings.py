"""Esquemas conceptuales originales, no láminas constructivas ni simbología normalizada."""
from pathlib import Path
import csv, math
import ezdxf

def conceptual(data, result, out):
    out=Path(out); out.mkdir(exist_ok=False)
    nodes={n['id']:n for n in data['nodes']}
    circuits={c['id']:c for c in data['circuits']}
    doc=ezdxf.new('R2010'); doc.units=4; m=doc.modelspace()
    for name,color in [('RP',5),('RS',3),('LP',4),('NODOS',7),('TEXTOS',7),('SED',2)]: doc.layers.new(name,dxfattribs={'color':color})
    def text(s,x,y,h=2.5): m.add_text(s,dxfattribs={'layer':'TEXTOS','height':h,'insert':(x,y)})
    text('ELECTROGRID PERU - UNIFILAR CONCEPTUAL / NO CONSTRUCTIVO',0,18,3)
    text('Sin escala. Carga equilibrada. Sin protecciones ni simbologia normativa.',0,11,2.5)
    # Circuitos como carriles separados: el mismo nodo físico puede aparecer en dos niveles de tensión.
    for i,(cid,c) in enumerate(circuits.items()):
        edges=[s for s in data['segments'] if s['circuit']==cid]; children={}
        for s in edges: children.setdefault(s['from'],[]).append(s)
        layout={}; count=[0]
        def walk(n,depth):
            ch=children.get(n,[])
            if ch:
                ys=[walk(s['to'],depth+1) for s in ch]; yy=sum(ys)/len(ys)
            else: yy=-count[0]*20; count[0]+=1
            layout[n]=(depth*55,yy); return yy
        walk(c['root'],0)
        # El offset depende de las hojas de los circuitos anteriores.
        if i==0: offset=-12
        else: offset=next_offset
        next_offset=offset+min(y for x,y in layout.values())-45
        def p(n): x,y=layout[n]; return (x,y+offset)
        text(f"{cid} | {c['kind']} | {c['voltage_v']} V",0,offset+6)
        if c.get('parent_circuit'):
            t=c.get('transformer'); note=f"Desde {c['parent_circuit']} @ {c['root']}"+(f" / SED {t['rated_kva']} kVA" if t else '')
            text(note,0,offset-7,2)
        for s in edges:
            a,b=p(s['from']),p(s['to']); m.add_line(a,b,dxfattribs={'layer':c['kind']})
            text(s['id'],(a[0]+b[0])/2,(a[1]+b[1])/2+2,2)
        for n in layout:
            x,y=p(n);m.add_circle((x,y),1.3,dxfattribs={'layer':'NODOS'});text(n,x+2,y-4,2)
    path=out/'unifilar_conceptual.dxf';doc.saveas(path)
    if ezdxf.readfile(path).audit().errors: raise ValueError('Error de auditoría DXF unifilar')
    with (out/'pendientes_por_tramo.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['tramo','circuito','distancia_cuadricula_m','delta_z_m','pendiente_pct','longitud_electrica_declarada_m'])
        for s in data['segments']:
            a,b=nodes[s['from']],nodes[s['to']];d=math.hypot(b['e']-a['e'],b['n']-a['n']);dz=b['z']-a['z'];w.writerow([s['id'],s['circuit'],d,dz,100*dz/d,s['length_m']])
    (out/'README.txt').write_text('Unifilar conceptual sin escala ni símbolos normalizados. No contiene protecciones, neutro ni detalles constructivos. La pendiente usa cotas de nodos, no un perfil topográfico continuo.\n',encoding='utf-8')
