"""Cálculos de cribado; no certifican cumplimiento normativo ni diseño final."""
from math import sqrt, isfinite, pi, log
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP

def positivo(x, nombre, cero=False):
    if not isfinite(x) or x < 0 or (x == 0 and not cero):
        raise ValueError(f'{nombre}: valor fuera de rango')
    return x

def fp(cos):
    if not 0 < cos <= 1: raise ValueError('factor de potencia debe estar en (0,1]')
    return cos

def resistencia(r20_ohm_km, temperatura_c, alpha=0.0036):
    return positivo(positivo(r20_ohm_km,'R20')*(1+positivo(alpha,'alpha')*(temperatura_c-20)),'R(T)')

def demanda_kw(usuarios, w_lote, simultaneidad, luminarias=0, w_luminaria=0, especiales_kw=0):
    if not 0<=simultaneidad<=1: raise ValueError('simultaneidad fuera de rango')
    if not all(isinstance(n,int) and n>=0 for n in (usuarios,luminarias)): raise ValueError('cantidades enteras no negativas')
    return (usuarios*positivo(w_lote,'W/lote',True)*simultaneidad+luminarias*positivo(w_luminaria,'W/luminaria',True))/1000+positivo(especiales_kw,'especiales',True)

def corriente_a(p_kw, v_v, cos, trifasico=True):
    return 1000*positivo(p_kw,'P',True)/(positivo(v_v,'V')*fp(cos)*(sqrt(3) if trifasico else 1))

def potencia_kva(p_kw,cos): return positivo(p_kw,'P',True)/fp(cos)

def transformador_kva(p_kw,cos,catalogo,reserva=0):
    s=potencia_kva(p_kw,cos)*(1+positivo(reserva,'reserva',True))
    for k in sorted(catalogo):
        if positivo(k,'kVA')>=s:return k
    raise ValueError('sin potencia suficiente en catálogo')

def caida_v(i_a, longitud_m, r_ohm_km, x_ohm_km, cos, trifasico=True):
    # Aproximación longitudinal, equilibrada, cargas inductivas; monofásico 2 hilos iguales.
    return (sqrt(3) if trifasico else 2)*positivo(i_a,'I',True)*positivo(longitud_m,'L',True)/1000*(positivo(r_ohm_km,'R',True)*fp(cos)+positivo(x_ohm_km,'X',True)*sqrt(1-cos*cos))

def perdidas_kw(i_a,longitud_m,r_ohm_km,trifasico=True):
    return (3 if trifasico else 2)*positivo(i_a,'I',True)**2*positivo(longitud_m,'L',True)/1000*positivo(r_ohm_km,'R',True)/1000

def cortocircuito_fuente_a(scc_mva,v_v):
    return positivo(scc_mva,'Scc')*1e6/(sqrt(3)*positivo(v_v,'V'))

def flecha_parabolica_m(peso_n_m,vano_m,tension_horizontal_n):
    # Solo vano nivelado, carga uniforme y flecha pequeña; no calcula tensión de estado.
    return positivo(peso_n_m,'w')*positivo(vano_m,'vano')**2/(8*positivo(tension_horizontal_n,'H'))

def pat_varilla_ohm(resistividad_ohm_m,longitud_m,diametro_m):
    # Aproximación suelo homogéneo, electrodo vertical aislado, L >> d.
    l=positivo(longitud_m,'L');d=positivo(diametro_m,'d')
    if l/d<20:raise ValueError('aproximación no válida para L/d < 20')
    return positivo(resistividad_ohm_m,'rho')/(2*pi*l)*(log(8*l/d)-1)

@dataclass(frozen=True)
class Tramo:
    id: str
    desde: str
    hasta: str
    longitud_m: float
    r_ohm_km: float
    x_ohm_km: float

def radial_balanceada(raiz,tramos,cargas_kw,v_v,cos):
    """Carga constante aproximada a tensión nominal, cosφ común; árbol trifásico."""
    fp(cos);positivo(v_v,'V'); hijos={}; padres={}; ids=set()
    for t in tramos:
        if t.id in ids or t.hasta in padres or t.hasta==raiz:raise ValueError('no es árbol radial')
        ids.add(t.id);padres[t.hasta]=t.desde;hijos.setdefault(t.desde,[]).append(t)
    nodos={raiz}|set(padres)|set(hijos)
    if set(cargas_kw)-nodos:raise ValueError('carga en nodo desconocido')
    visitados=set(); aguas={}
    def sumar(n):
        if n in visitados:raise ValueError('ciclo')
        visitados.add(n); p=positivo(cargas_kw.get(n,0),'carga',True)
        for t in hijos.get(n,[]): p+=sumar(t.hasta)
        aguas[n]=p;return p
    sumar(raiz)
    if visitados!=nodos:raise ValueError('red desconectada')
    resultados=[]
    def propagar(n,caida):
        for t in hijos.get(n,[]):
            i=corriente_a(aguas[t.hasta],v_v,cos); dv=caida_v(i,t.longitud_m,t.r_ohm_km,t.x_ohm_km,cos)
            total=caida+dv
            resultados.append(dict(tramo=t.id,p_kw=aguas[t.hasta],i_a=i,caida_v=dv,caida_acum_pct=100*total/v_v,perdidas_kw=perdidas_kw(i,t.longitud_m,t.r_ohm_km)))
            propagar(t.hasta,total)
    propagar(raiz,0);return resultados

def presupuesto(materiales,montaje,transporte_pct,gg_pct,utilidad_pct,igv_pct):
    def d(x):return Decimal(str(positivo(x,'importe o tasa',True)))
    def m(x):return x.quantize(Decimal('.01'),rounding=ROUND_HALF_UP)
    a,b=d(materiales),d(montaje);c=m(a*d(transporte_pct)/100);directo=m(a+b+c)
    gg=m(directo*d(gg_pct)/100);u=m(directo*d(utilidad_pct)/100);subtotal=m(directo+gg+u);igv=m(subtotal*d(igv_pct)/100)
    return dict(transporte=c,directo=directo,gg=gg,utilidad=u,subtotal=subtotal,igv=igv,total=subtotal+igv)
