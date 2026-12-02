import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from rp_rs.calculos import Tramo,radial_balanceada,presupuesto
for v in (22900,380):
 print(f'Red sintética {v} V')
 print(json.dumps(radial_balanceada('SED',[Tramo('T1','SED','N1',100,.686,.093),Tramo('T2','N1','N2',70,.686,.093)],{'N1':5,'N2':10},v,.9),indent=2))
print('Presupuesto RS Chilla:',presupuesto(349438.72,87179.86,3,3.44124794,2,18))
