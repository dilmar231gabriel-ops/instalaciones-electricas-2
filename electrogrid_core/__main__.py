import argparse, json
from pathlib import Path
from .engine import solve
from .pipeline import generate

def main():
    p=argparse.ArgumentParser(description='ElectroGrid Perú: ingeniería preliminar RP/RS')
    sub=p.add_subparsers(dest='command',required=True)
    for name in ('validate','calculate','generate'):
        q=sub.add_parser(name); q.add_argument('project',type=Path)
        if name=='generate': q.add_argument('output',type=Path)
    a=p.parse_args()
    try:
        r=generate(a.project,a.output) if a.command=='generate' else solve(json.loads(a.project.read_text(encoding='utf-8')))
        print('Proyecto válido para el modelo preliminar' if a.command=='validate' else json.dumps(r,ensure_ascii=False,indent=2))
    except (ValueError,KeyError,TypeError,OSError) as exc: p.exit(2,f'Error: {exc}\n')
if __name__=='__main__': main()
