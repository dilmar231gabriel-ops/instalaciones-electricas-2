import unittest
from decimal import Decimal
from math import sqrt
from rp_rs.calculos import *
class Calculos(unittest.TestCase):
 def test_resistencias_chilla(self):
  for a,b in [(0.868,.930),(.641,.686),(.443,.474),(.320,.343)]:
   self.assertAlmostEqual(resistencia(a,40),a*1.072,places=9)
   # La tabla del expediente difiere hasta 0.001152 ohm/km; se registra, no se corrige.
   self.assertAlmostEqual(resistencia(a,40),b,delta=.002)
 def test_corriente_rp(self):self.assertAlmostEqual(corriente_a(100,22900,.9),100000/(sqrt(3)*22900*.9))
 def test_corriente_rs(self):self.assertAlmostEqual(corriente_a(10,380,1),15.1934281366)
 def test_demanda(self):self.assertEqual(demanda_kw(100,800,.5,20,50),41)
 def test_transformador_chilla(self):self.assertEqual(transformador_kva(141.13,.9,[100,160,250]),160)
 def test_capacidad_insuficiente(self):
  with self.assertRaises(ValueError):transformador_kva(200,.9,[100,160])
 def test_caida(self):self.assertAlmostEqual(caida_v(20,100,.686,.093,1),sqrt(3)*2*.686)
 def test_perdidas(self):self.assertAlmostEqual(perdidas_kw(20,100,.686),.08232)
 def test_scc_fuente(self):self.assertAlmostEqual(cortocircuito_fuente_a(250,22900),6302.950537,places=5)
 def test_radial(self):
  a=radial_balanceada('S',[Tramo('1','S','A',100,.686,.093),Tramo('2','A','B',100,.686,.093)],{'A':5,'B':10},380,.9)
  self.assertEqual(a[0]['p_kw'],15);self.assertGreater(a[1]['caida_acum_pct'],a[0]['caida_acum_pct'])
 def test_desconectada(self):
  with self.assertRaises(ValueError):radial_balanceada('S',[Tramo('1','A','B',100,1,0)],{},380,1)
 def test_multipadre(self):
  with self.assertRaises(ValueError):radial_balanceada('S',[Tramo('1','S','B',100,1,0),Tramo('2','A','B',100,1,0)],{},380,1)
 def test_flecha(self):self.assertEqual(flecha_parabolica_m(10,40,1000),2)
 def test_pat(self):self.assertGreater(pat_varilla_ohm(100,2.4,.016),0)
 def test_presupuesto_rs(self):self.assertEqual(presupuesto(349438.72,87179.86,3,3.44124794,2,18)['total'],Decimal('556286.99'))
 def test_presupuesto_rp(self):self.assertEqual(presupuesto(123208.59,20641.06,3,3.44124794,2,18)['total'],Decimal('183577.62'))
 def test_fp_invalido(self):
  with self.assertRaises(ValueError):corriente_a(1,380,0)
if __name__=='__main__':unittest.main()
