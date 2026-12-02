"""Descarga solo URLs directas de PDF registradas; no evade login ni paywalls."""
from pathlib import Path
from urllib.request import urlopen,Request
import csv,json,hashlib,datetime, argparse
root=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--destino',type=Path,default=root.parent/'biblioteca_local'/'descargas_web');a=p.parse_args();a.destino.mkdir(parents=True,exist_ok=True)
registro=[]
with (root/'referencias/fuentes.csv').open(encoding='utf-8-sig') as f:
 for row in csv.DictReader(f):
  url=row['url_directa']; item={'id':row['id'],'url':url,'fecha_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
  if not url:continue
  try:
   with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0 (reference library)'}),timeout=45) as res:
    data=res.read(100*1024*1024+1)
   if len(data)>100*1024*1024 or not data.startswith(b'%PDF-'):raise ValueError('Respuesta no PDF o supera 100 MB')
   out=a.destino/(row['id']+'.pdf');out.write_bytes(data);item.update(estado='descargado',archivo=out.name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
  except Exception as e:item.update(estado='fallo',error=str(e))
  registro.append(item);print(item['id'],item['estado'])
(a.destino/'manifiesto.json').write_text(json.dumps(registro,indent=2,ensure_ascii=False),encoding='utf8')
