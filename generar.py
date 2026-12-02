"""Entrada unificada. Los volúmenes son borradores con pendientes explícitos."""
import argparse, json, shutil, csv
from pathlib import Path
from electrogrid_core.pipeline import generate
from rp_rs.ingenieria import cuadro_cargas, corrientes_fase

ROOT=Path(__file__).resolve().parent

def expediente(proyecto, salida):
    proyecto=Path(proyecto); salida=Path(salida)
    datos=json.loads(proyecto.read_text(encoding='utf8'))
    resultado=generate(proyecto,salida)
    for tipo in sorted({c['kind'] for c in datos['circuits']} | ({'SED'} if any('transformer' in c for c in datos['circuits']) else set())):
        modelo=ROOT/'modelos'/tipo
        if not modelo.is_dir():continue
        destino=salida/'BORRADORES_EXPEDIENTE'/tipo
        shutil.copytree(modelo,destino)
        (destino/'RESULTADOS_DISPONIBLES.md').write_text('# Resultados preliminares\n\nConsultar ../../resultados.json, ../../circuitos.csv, ../../calculos_tramos.csv y ../../verificaciones.csv. Planos conceptuales en ../../CAD_GIS y ../../ESQUEMAS. No se rellenan valores faltantes ni se certifica conformidad.\n',encoding='utf8')
    # Los entregables del pipeline base mantienen su propio manifiesto; este archivo cubre el paquete extendido.
    import hashlib,zipfile
    archivos=[p for p in salida.rglob('*') if p.is_file() and p.name not in ('SHA256_FINAL.txt','expediente_borrador.zip')]
    (salida/'SHA256_FINAL.txt').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(salida).as_posix()}\n' for p in sorted(archivos)),encoding='utf8')
    with zipfile.ZipFile(salida/'expediente_borrador.zip','w',zipfile.ZIP_DEFLATED) as z:
        for p in archivos+[salida/'SHA256_FINAL.txt']:z.write(p,p.relative_to(salida))
    return resultado

def cargas(entrada, vln):
    with Path(entrada).open(encoding='utf-8-sig',newline='') as f:
        filas=[dict(x,qty=int(x['qty']),unit_w=float(x['unit_w']),simult=float(x['simult']),pf=float(x['pf'])) for x in csv.DictReader(f)]
    q=cuadro_cargas(filas);return dict(q,corrientes=corrientes_fase(q,vln))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description='Instalaciones Eléctricas 2 — ingeniería preliminar')
    sub=parser.add_subparsers(dest='cmd',required=True)
    p=sub.add_parser('expediente');p.add_argument('proyecto');p.add_argument('salida')
    p=sub.add_parser('cargas');p.add_argument('csv');p.add_argument('--vln',type=float,required=True)
    a=parser.parse_args()
    print(json.dumps(expediente(a.proyecto,a.salida) if a.cmd=='expediente' else cargas(a.csv,a.vln),ensure_ascii=False,indent=2))
