"""Relaciones de ingeniería de gabinete, SI. No son reglas normativas ni diseño firmado."""
from math import sqrt, tan, acos, cosh, sinh, hypot, radians, sin, cos, pi
from cmath import rect
from .calculos import positivo, fp

def cuadro_cargas(filas):
    """qty, unit_w, simult, pf, phase=A/B/C/ABC; inductivo, tensión no incluida."""
    p=[0.,0.,0.]; q=[0.,0.,0.]; detalle=[]
    for f in filas:
        n=f['qty']; s=f['simult']; c=fp(f['pf']); phase=f['phase']
        if type(n) is not int or n<0 or not 0<=s<=1 or phase not in ('A','B','C','ABC'): raise ValueError('carga inválida')
        kw=n*positivo(f['unit_w'],'W',True)*s/1000; kvar=kw*tan(acos(c)); ids=range(3) if phase=='ABC' else ['ABC'.index(phase)]
        for j in ids: p[j]+=kw/len(ids); q[j]+=kvar/len(ids)
        detalle.append(dict(f,p_kw=kw,q_kvar=kvar,s_kva=hypot(kw,kvar)))
    return dict(filas=detalle,p_kw=sum(p),q_kvar=sum(q),s_kva=hypot(sum(p),sum(q)),p_fase_kw=p,q_fase_kvar=q)

def corrientes_fase(cargas,v_ln):
    """Fasores a tensión nominal ideal, sin impedancias ni armónicos."""
    v=positivo(v_ln,'V fase-neutro'); i=[complex(p,-q)*1000/v*rect(1,-j*2*pi/3) for j,(p,q) in enumerate(zip(cargas['p_fase_kw'],cargas['q_fase_kvar']))]
    return dict(fases_a=[abs(x) for x in i],neutro_a=abs(sum(i)))

def proyeccion_demanda(p0_kw,tasa_anual,anios):
    if type(anios) is not int or anios<0 or not -1<tasa_anual: raise ValueError('horizonte/tasa')
    return positivo(p0_kw,'P0',True)*(1+tasa_anual)**anios

def falla_trifasica(v_ll,z_r,z_x):
    """IEC-style red equivalente: Z total por fase en ohmios, sin factor c."""
    return positivo(v_ll,'V')/(sqrt(3)*positivo(hypot(z_r,z_x),'Z'))

def impedancia_trafo_ohm(v_ll,kva,uk_pct):
    return positivo(uk_pct,'uk')/100*positivo(v_ll,'V')**2/(1000*positivo(kva,'kVA'))

def energia_perdida_kwh(perdida_pico_kw,horas,factor_perdidas):
    if not 0<=factor_perdidas<=1: raise ValueError('factor de pérdidas')
    return positivo(perdida_pico_kw,'kW',True)*positivo(horas,'h',True)*factor_perdidas

def iluminancia_media_lux(n,flujo_lm,cu,fm,area_m2):
    if type(n) is not int or n<0 or not 0<cu<=1 or not 0<fm<=1: raise ValueError('parámetros iluminación')
    return n*positivo(flujo_lm,'lm')*cu*fm/positivo(area_m2,'m2')

def iluminancia_punto_lux(intensidad_cd,altura_m,dist_horizontal_m):
    h=positivo(altura_m,'h'); d=positivo(dist_horizontal_m,'d',True)
    return positivo(intensidad_cd,'cd',True)*h/(h*h+d*d)**1.5

def uniformidad(e_lux):
    if not e_lux: raise ValueError('malla vacía')
    e=[positivo(x,'lux',True) for x in e_lux]; avg=positivo(sum(e)/len(e),'promedio'); return min(e)/avg

def catenaria(vano_m,peso_n_m,horizontal_n):
    """Vano nivelado, carga uniforme por longitud de cable; sin viento lateral."""
    l=positivo(vano_m,'vano'); w=positivo(peso_n_m,'w'); H=positivo(horizontal_n,'H'); a=H/w; u=l/(2*a)
    return dict(flecha_m=a*(cosh(u)-1),longitud_m=2*a*sinh(u),tension_apoyo_n=H*cosh(u))

def cambio_estado_parabolico(vano_m,w1,w2,h1,ea_n,alpha,delta_t):
    """Compatibilidad aproximada L/Lvano=1+w²l²/(24H²), elasticidad lineal. Vano nivelado."""
    l=positivo(vano_m,'vano'); w1=positivo(w1,'w1'); w2=positivo(w2,'w2'); h1=positivo(h1,'H1'); ea=positivo(ea_n,'EA'); alpha=positivo(alpha,'alpha',True)
    objetivo=w1*w1*l*l/(24*h1*h1)-h1/ea+alpha*delta_t
    def f(h):return w2*w2*l*l/(24*h*h)-h/ea-objetivo
    lo=1e-6; hi=max(h1,1.)
    while f(hi)>0: hi*=2
    for _ in range(100):
        mid=(lo+hi)/2
        if f(mid)>0:lo=mid
        else:hi=mid
    return (lo+hi)/2

def viento_lineal_n_m(presion_pa,diametro_m,cd=1):
    return positivo(presion_pa,'Pa',True)*positivo(diametro_m,'m')*positivo(cd,'Cd')

def fuerza_angulo_n(tension_n,angulo_grados):
    if not 0<=angulo_grados<=180:raise ValueError('ángulo')
    return 2*positivo(tension_n,'T',True)*sin(radians(angulo_grados)/2)

def momento_base_nm(cargas):
    """Componentes horizontales Fx,Fy [N] y altura [m], sin peso ni cimentación."""
    mx=my=0.
    for fx,fy,h in cargas:
        h=positivo(h,'altura',True); mx-=fy*h; my+=fx*h
    return dict(mx_nm=mx,my_nm=my,resultante_nm=hypot(mx,my))

def retenida_n(fuerza_horizontal_n,angulo_suelo_deg):
    if not 0<=angulo_suelo_deg<90:raise ValueError('ángulo respecto al suelo')
    return positivo(fuerza_horizontal_n,'F',True)/cos(radians(angulo_suelo_deg))

def presion_base_pa(fuerza_n,area_m2):
    """Solo presión media vertical; no verifica vuelco, suelo ni excentricidad."""
    return positivo(fuerza_n,'N',True)/positivo(area_m2,'m2')

def metrado_armados(planilla,catalogo):
    """planilla: codigo->cantidad; catalogo: codigo->material->cantidad por armado."""
    r={}
    for codigo,n in planilla.items():
        if type(n) is not int or n<0 or codigo not in catalogo:raise ValueError('armado inválido')
        for material,q in catalogo[codigo].items():r[material]=r.get(material,0)+n*positivo(q,'cantidad',True)
    return r
