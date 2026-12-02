"""Exportaciones abiertas y memoria preliminar trazables."""
import csv, hashlib, html, json, shutil, tempfile, zipfile
from pathlib import Path
from electrogrid_seed.export import export
from .engine import solve
from .drawings import conceptual

def write_csv(path,rows,fields):
    with path.open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)

def generate(project,output):
    project=Path(project); out=Path(output)
    if out.exists(): raise FileExistsError('La salida no debe existir; no se sobrescribe')
    data=json.loads(project.read_text(encoding='utf-8')); result=solve(data)
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        work=Path(tmp)/'resultado'; work.mkdir(); export(project,work/'CAD_GIS'); conceptual(data,result,work/'ESQUEMAS')
        (work/'resultados.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
        rows=[{'circuito':k,**r} for k,c in result['circuits'].items() for r in c['segments']]
        write_csv(work/'calculos_tramos.csv',rows,['circuito','tramo','p_kw','i_a','caida_v','caida_acum_pct','perdidas_kw'])
        summary=[{'circuito':k,**{a:b for a,b in c.items() if a!='segments'}} for k,c in result['circuits'].items()]
        fields=['circuito','kind','voltage_v','pf','local_kw','downstream_kw','loss_kw','input_kw','max_drop_pct']
        write_csv(work/'circuitos.csv',summary,fields)
        write_csv(work/'verificaciones.csv',result['checks'],['item','criterion','value','limit','unit','state'])
        e=html.escape
        table=''.join('<tr>'+''.join(f'<td>{e(str(round(r[k],5) if isinstance(r[k],float) else r[k]))}</td>' for k in fields)+'</tr>' for r in summary)
        report=f'''<!doctype html><html lang="es"><meta charset="utf-8"><title>ElectroGrid Perú</title><style>body{{font:16px system-ui;max-width:1100px;margin:45px auto;color:#17243c;padding:0 20px}}h1{{color:#16466d}}table{{border-collapse:collapse;width:100%}}td,th{{padding:8px;border:1px solid #c9d6e0;text-align:right}}th{{background:#eaf0f5}}.warn{{background:#fff3d7;padding:16px}}@media print{{body{{margin:10mm}}}}</style><h1>ElectroGrid Perú · memoria preliminar</h1><h2>{e(data.get('name','Proyecto'))}</h2><p class="warn">{'DATOS SINTÉTICOS' if data['synthetic'] else 'DATOS DECLARADOS POR EL USUARIO'} · NO APTO PARA CONSTRUCCIÓN · Cumplimiento normativo no evaluado.</p><p>Fuente: {e(data['source'])} · CRS: {e(data['crs'])} · Referencia vertical: {e(data['vertical_reference'])}</p><p>{e(result['method'])}</p><h2>Resultados por circuito</h2><table><thead><tr>{''.join(f'<th>{e(k)}</th>' for k in fields)}</tr></thead><tbody>{table}</tbody></table><h2>Archivos</h2><p>calculos_tramos.csv · circuitos.csv · verificaciones.csv · resultados.json · CAD_GIS/ · ESQUEMAS/</p><p>La geometría y la longitud eléctrica son entradas distintas. Las verificaciones de capacidad usan límites declarados, no límites normativos. Falta validar topografía, protecciones, cargas por fase, mecánica, servidumbres, precios y aprobación profesional.</p></html>'''
        (work/'memoria_preliminar.html').write_text(report,encoding='utf-8')
        (work/'SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(work).as_posix()}\n' for p in sorted(work.rglob('*')) if p.is_file()),encoding='utf-8')
        with zipfile.ZipFile(work/'entregables.zip','w',zipfile.ZIP_DEFLATED) as z:
            for p in sorted(work.rglob('*')):
                if p.is_file() and p.name!='entregables.zip': z.write(p,p.relative_to(work))
        shutil.move(str(work),str(out))
    return result
