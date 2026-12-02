# Arquitectura de integración v0.2

## Límite de la entrega
El anfitrión `expediente-lp-22.9kv` fue consultado mediante su README remoto (blob e9dbfec806e0fa1f11b4df0bd643d74c8b7396b3). Describe 15 pasos, 11 volúmenes, archivos Word, Excel, DXF y PDF. No se obtuvo un clon: DNS falló en el contenedor y GitHub rechazó la rama electrogrid-integracion con HTTP 403. No se inspeccionó ni ejecutó el código fuente LP completo. Esta entrega es un módulo aditivo, no un reemplazo o fusión comprobada del anfitrión. No modifica sus archivos.

## Núcleos
- Anfitrión: `generar.py`, `src/`, `proyectos/`, `herramientas/`; se conservan. Su YAML y su catálogo siguen siendo propios.
- `rp_rs/calculos.py`: biblioteca de cribado RP/RS previa, con fórmulas, presupuesto y pruebas Chilla.
- `electrogrid_seed/export.py`: exportador CAD/GIS del paquete entregado; se ajustó únicamente la exclusión del propio manifiesto de hashes.
- `electrogrid_core/engine.py`: valida el modelo JSON, resuelve árboles equilibrados por circuito, agrega demanda y pérdidas estimadas de hijos.
- `electrogrid_core/pipeline.py`: genera resultados, tablas CSV, memoria HTML, esquema y DXF, GIS y ZIP con manifiesto.
- `electrogrid_core/drawings.py`: unifilar conceptual por circuito y pendientes por tramo; no es plano constructivo.
- `referencias/`: fuentes catalogadas, no copia de expedientes externos. `casos/chilla.json`: extracto de parámetros de referencia proporcionados por usuario, no expediente aprobado. Mantenerlo local si no hay permiso de publicación.

## Modelo común (JSON v1.0)
`schema_version`, `name`, `synthetic`, `source`, `crs`, `vertical_reference`, `nodes`, `circuits`, `segments`, `loads`. IDs ASCII únicos dentro de cada entidad; coordenadas e/n/z en metros. CRS proyectado con unidades m; ejemplo UTM 19S EPSG:32719. `vertical_reference` obligatorio incluso si desconocido. Longitud eléctrica declarada separada de distancia horizontal. P en kW, tensión línea-línea V, FP inductivo (0,1], R/X en ohm/km, ampacidad A opcional. Transformador por enlace hijo: `primary_v`, `secondary_v`, `rated_kva`, `loss_kw` (opcional, 0 si omitido). Se exige cuando cambia tensión. Cada segmento pertenece a un circuito LP/RP/RS radial dirigido desde la raíz. Las cargas se asignan a nodos y circuitos. Hijos enlazan su raíz a un nodo del padre. No modelar múltiples secundarios de un único transformador como equipos independientes: agregarlos en un árbol o esperar implementación de SED compartida. Datos por fase, conductor neutro, generación, anillos, regulación, transformadores multi-devanado y LT no están implementados.

## Método y trazabilidad
Cálculo a tensión nominal, aproximación longitudinal, FP común por circuito. Se agrega P de cargas más pérdidas estimadas del hijo y pérdida declarada de transformador. Q no se transfiere entre circuitos; no es flujo AC no lineal, no hay caída interna del transformador. La corriente de tramos omite sus propias pérdidas aguas abajo; no aplicar a redes con caídas grandes. Comprobar capacidad contra datos declarados, sin corrección por altitud, temperatura ni norma. Resultados de cumplimiento normativo: NO EVALUADO. No se han validado los parámetros del ejemplo contra fabricantes; son sintéticos.

## Evolución
Esquema común -> validación -> motor por dominio -> resultados trazables -> CAD/GIS/planillas/documentos -> revisión. Una futura migración YAML↔JSON debe auditar campos y unidades del anfitrión y preservar sus 15 pasos; no se ha escrito conversor automático.
