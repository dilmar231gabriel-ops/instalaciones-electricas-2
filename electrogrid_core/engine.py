"""Modelo radial por circuitos; cribado equilibrado a tensión nominal, no flujo no lineal."""
from math import isfinite, hypot
from rp_rs.calculos import Tramo, radial_balanceada, potencia_kva, positivo, fp
from pyproj import CRS
import re

def ident(s):
    if not isinstance(s,str) or not re.fullmatch(r'[A-Za-z0-9_-]+',s):
        raise ValueError(f'Identificador inválido: {s!r}')
    return s

def index(rows):
    result={}
    for row in rows:
        k=ident(row['id'])
        if k in result: raise ValueError(f'ID duplicado: {k}')
        result[k]=row
    return result

def number(x,name,zero=False):
    if isinstance(x,bool) or not isinstance(x,(int,float)):
        raise ValueError(f'{name}: se requiere número')
    return positivo(x,name,zero)

def solve(data):
    if data.get('schema_version')!='1.0': raise ValueError('schema_version debe ser 1.0')
    if type(data.get('synthetic')) is not bool: raise ValueError('synthetic debe ser booleano')
    if not isinstance(data.get('vertical_reference'),str) or not data['vertical_reference'].strip(): raise ValueError('Indicar referencia vertical o desconocida')
    if not isinstance(data.get('source'),str) or not data['source'].strip(): raise ValueError('Indicar procedencia')
    crs=CRS.from_user_input(data['crs'])
    if not crs.is_projected or len(crs.axis_info)<2 or any(abs(a.unit_conversion_factor-1)>1e-9 for a in crs.axis_info[:2]): raise ValueError('CRS proyectado en metros requerido')
    nodes=index(data['nodes']); segments=index(data['segments']); circuits=index(data['circuits'])
    if not nodes or not segments or not circuits: raise ValueError('Proyecto vacío')
    for n in nodes.values():
        if any(isinstance(n[k],bool) or not isinstance(n[k],(int,float)) or not isfinite(n[k]) for k in ('e','n','z')): raise ValueError('Coordenada inválida')
    cn={}; edges={}; children={k:[] for k in circuits}; roots=[]
    for k,c in circuits.items():
        if c['kind'] not in {'LP','RP','RS'} or c['root'] not in nodes: raise ValueError('Circuito inválido')
        number(c['voltage_v'],'V'); fp(number(c['pf'],'FP'))
        edges[k]=[]; cn[k]={c['root']}
    for s in segments.values():
        k=s['circuit']; a=s['from']; b=s['to']
        if k not in circuits or a not in nodes or b not in nodes or a==b or s['kind']!=circuits[k]['kind']: raise ValueError('Tramo inválido')
        length=number(s['length_m'],'longitud eléctrica')
        if hypot(nodes[a]['e']-nodes[b]['e'],nodes[a]['n']-nodes[b]['n'])<=0: raise ValueError('Geometría de tramo degenerada')
        edges[k].append(Tramo(s['id'],a,b,length,number(s['r_ohm_km'],'R',True),number(s['x_ohm_km'],'X',True))); cn[k].update((a,b))
        if 'ampacity_a' in s: number(s['ampacity_a'],'ampacidad')
    if set(nodes)!=set().union(*cn.values()): raise ValueError('Nodos no utilizados')
    for k,c in circuits.items():
        p=c.get('parent_circuit'); tr=c.get('transformer')
        if not edges[k]: raise ValueError('Circuito sin tramos')
        if p is None:
            if tr is not None: raise ValueError('Transformador sin circuito padre')
            roots.append(k)
        else:
            if p not in circuits or p==k or c['root'] not in cn[p]: raise ValueError('Enlace entre circuitos inválido')
            children[p].append(k)
            changed=circuits[p]['voltage_v']!=c['voltage_v']
            if changed and not tr: raise ValueError('Cambio de tensión sin transformador')
            if tr:
                number(tr['rated_kva'],'kVA'); number(tr.get('loss_kw',0),'pérdida transformador',True)
                if tr['primary_v']!=circuits[p]['voltage_v'] or tr['secondary_v']!=c['voltage_v']: raise ValueError('Relación de transformación inconsistente')
    if not roots: raise ValueError('No hay circuito fuente')
    loads={k:{} for k in circuits}
    for load in index(data['loads']).values():
        k=load['circuit']; n=load['node']
        if k not in cn or n not in cn[k]: raise ValueError('Carga fuera del circuito')
        loads[k][n]=loads[k].get(n,0)+number(load['kw'],'carga',True)
    results={}; checks=[]; active=set()
    def run(k):
        if k in active or k in results: raise ValueError('Ciclo o circuito repetido')
        active.add(k); c=circuits[k]; l=dict(loads[k])
        for child in children[k]:
            rr=run(child); cc=circuits[child]; tr=cc.get('transformer'); upstream=rr['input_kw']
            if tr:
                kva=potencia_kva(upstream,cc['pf']); rating=tr['rated_kva']
                checks.append({'item':child,'criterion':'capacidad SED declarada (sin verificación normativa)','value':kva,'limit':rating,'unit':'kVA','state':'OK' if kva<=rating else 'EXCEDE'})
                upstream+=tr.get('loss_kw',0)
            l[cc['root']]=l.get(cc['root'],0)+upstream
        rows=radial_balanceada(c['root'],edges[k],l,c['voltage_v'],c['pf'])
        for row in rows:
            cap=segments[row['tramo']].get('ampacity_a')
            if cap is not None: checks.append({'item':row['tramo'],'criterion':'ampacidad declarada (sin correcciones ambientales)','value':row['i_a'],'limit':cap,'unit':'A','state':'OK' if row['i_a']<=cap else 'EXCEDE'})
        loss=sum(r['perdidas_kw'] for r in rows); p=sum(l.values())
        result={'kind':c['kind'],'voltage_v':c['voltage_v'],'pf':c['pf'],'local_kw':sum(loads[k].values()),'downstream_kw':p-sum(loads[k].values()),'loss_kw':loss,'input_kw':p+loss,'max_drop_pct':max(r['caida_acum_pct'] for r in rows),'segments':rows}
        results[k]=result; active.remove(k); return result
    for k in roots: run(k)
    if set(results)!=set(circuits): raise ValueError('Circuitos desconectados o ciclo de dependencias')
    return {'schema_version':'1.0','synthetic':data['synthetic'],'method':'Radial trifásico equilibrado, tensión nominal y FP común por circuito. Se agregan P y pérdidas estimadas de hijos; Q no se conserva entre circuitos. No es flujo de potencia ni certificación.', 'circuits':results,'checks':checks,'normative_status':'NO EVALUADO'}
