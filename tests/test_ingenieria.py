import pytest
from rp_rs.ingenieria import *

def test_cuadro_equilibrado():
    a=cuadro_cargas([dict(qty=3,unit_w=1000,simult=1,pf=1,phase='ABC')]); assert a['p_kw']==3; assert corrientes_fase(a,200)['neutro_a']==pytest.approx(0,abs=1e-12)
def test_cuadro_desbalance():
    a=cuadro_cargas([dict(qty=2,unit_w=1000,simult=.5,pf=1,phase='A')]); assert corrientes_fase(a,200)['neutro_a']==5
def test_carga_invalida():
    with pytest.raises(ValueError):cuadro_cargas([dict(qty=1,unit_w=10,simult=2,pf=1,phase='A')])
def test_proyeccion():assert proyeccion_demanda(100,.1,2)==pytest.approx(121)
def test_falla():assert falla_trifasica(400,0,.1)==pytest.approx(2309.401,rel=1e-6)
def test_impedancia():assert impedancia_trafo_ohm(400,100,4)==pytest.approx(.064)
def test_perdidas():assert energia_perdida_kwh(2,100,.5)==100
def test_lux():assert iluminancia_media_lux(2,1000,.5,.8,100)==8
def test_punto():assert iluminancia_punto_lux(1000,10,0)==10
def test_uniformidad():assert uniformidad([5,15])==.5
def test_catenaria():
    r=catenaria(40,10,10000);assert r['flecha_m']==pytest.approx(.2,rel=1e-3);assert r['longitud_m']>40

def test_estado_identico():assert cambio_estado_parabolico(40,10,10,10000,2e6,2e-5,0)==pytest.approx(10000)
def test_estado_termico():assert cambio_estado_parabolico(40,10,10,10000,2e6,2e-5,30)<10000
def test_viento():assert viento_lineal_n_m(500,.02)==10
def test_angulo():assert fuerza_angulo_n(1000,60)==pytest.approx(1000)
def test_momento():assert momento_base_nm([(100,0,10),(0,100,10)])['resultante_nm']==pytest.approx(1414.213562)
def test_retenida():assert retenida_n(1000,60)==pytest.approx(2000)
def test_presion():assert presion_base_pa(1000,.5)==2000
def test_metrado():assert metrado_armados({'A':3,'B':2},{'A':{'perno':2},'B':{'perno':1}})=={'perno':8}
