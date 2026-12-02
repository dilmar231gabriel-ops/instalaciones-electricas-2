import argparse
from pathlib import Path
from .export import export
p=argparse.ArgumentParser(description='Exportación preliminar de coordenadas y geometrías eléctricas')
p.add_argument('project',type=Path)
p.add_argument('output',type=Path)
a=p.parse_args()
export(a.project,a.output)
