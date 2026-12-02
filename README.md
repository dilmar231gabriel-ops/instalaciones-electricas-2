# Instalaciones Eléctricas 2 · Perú
Repositorio académico y técnico autónomo, versión 1.0 de entrega. Prioridad: redes primarias (RP), redes secundarias (RS) y subestaciones (SED); línea primaria (LP) como complemento. No es un expediente aprobado ni un software certificado. Base principal: expediente Chilla aportado por el usuario, cuyo RAR contiene 57 archivos y ocho volúmenes de RS, con Excel común RP–RS; no contiene una memoria RP completa. Los modelos RP, LP y SED son complementos originales, no documentos atribuidos al proyectista.

## Uso
Python 3.12 recomendado. En PowerShell o terminal, desde esta carpeta:
```bash
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python generar.py cargas examples/cuadro_cargas_demo.csv --vln 220
python generar.py expediente examples/proyecto_rp_rs.json salida/demo
```
La salida no debe existir. El expediente generado contiene archivos de cálculo CSV/JSON, memoria HTML, DXF conceptual y GIS, ocho modelos Markdown por componente y ZIP. Los borradores conservan los campos PENDIENTE, no son documentos completos de construcción. El cuadro de cargas CLI es independiente del flujo radial: integrar por fase en el motor es trabajo futuro.

## Organización
- `modelos/RP`, `RS`, `SED`, `LP`: 32 modelos de volúmenes, ocho por componente, basados en estructura Chilla y adaptados al alcance.
- `rp_rs/`: cálculos eléctricos, mecánicos, alumbrado, costos y cuadros de cargas.
- `electrogrid_core/`, `electrogrid_seed/`: flujo radial equilibrado aproximado, CAD/GIS y exportaciones.
- `plantillas/`: tablas CSV para captura de datos, materiales, armados, AP, APU, verificaciones.
- `armados/`: catálogo pendiente de normalización; las láminas originales están en biblioteca local.
- `normativa/`: matriz de fuentes oficiales peruanas, aplicación y límites de verificación.
- `referencias/`: bibliografía previa, enlaces y descargador opcional. Los documentos externos no están descargados.
- `casos/`: extracto numérico Chilla (no validación completa); `examples/`: caso sintético ejecutable.
- `AGENTS.md`, `CLAUDE.md`: instrucciones para agentes IA. El prompt maestro es una especificación aspiracional.
- `tests/`: comprobaciones numéricas y de exportaciones; GitHub Actions preparado.

## Base principal y otros repositorios
La biblioteca privada se entrega en una carpeta hermana, NO subir al Git público sin revisar licencias/autorizaciones. Consulte `docs/BASE_CHILLA.md`. El antiguo Git LP sigue independiente: https://github.com/dilmar231gabriel-ops/expediente-lp-22.9kv . No se clonó ni auditó su código remoto para esta entrega. Su README documenta un motor LP adicional de 15 pasos; puede integrarse posteriormente como módulo separado tras pruebas de regresión. Este repositorio no depende de él para ejecutar la demo RP/RS.

## Alcance y verificación
Leer `docs/METODOLOGIA_CALCULOS.md`, `normativa/README.md`, `docs/ESTADO_FINAL.md` y `docs/VALIDACION_CHILLA.md`. No publicar archivos profesionales de terceros, ni ejecutar macros de Office. Antes de un proyecto real, confirmar punto de diseño, tipo de red, alcance normativo, topografía, suelo, clima, fotometría, catálogos, precios y revisión de ingeniero habilitado. No generar firma, CIP ni sello ficticio.
