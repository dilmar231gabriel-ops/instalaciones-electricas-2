# PROMPT MAESTRO — Integración de ingeniería eléctrica, geomática y CAD

Actúa como equipo de ingeniería mecánica eléctrica, sistemas de potencia, topografía, geodesia, estructuras, desarrollo científico, CAD/GIS y DevOps. Integra este paquete al repositorio anfitrión, sin destruir funcionalidades ni reemplazar su licencia. El contexto inicial es Perú y Puno; generaliza los parámetros. El resultado debe ser un sistema original y reproducible, no una copia de software comercial.

## 1. Auditoría y reglas obligatorias
- Lee el repositorio anfitrión, AGENTS.md, CLAUDE.md y pruebas. Registra estado de git, dependencias y arquitectura. Trabaja en rama independiente sin alterar cambios del usuario.
- Lee docs/REPOSITORIOS.md e INTEROPERABILIDAD.md. Verifica los enlaces upstream, licencias, versiones, commits, ejemplos oficiales y API; clasifica cada candidato como dependencia, referencia, opcional o descartado. No clones todo indiscriminadamente. Fija versiones reproducibles y conserva atribuciones. No redistribuyas material propietario no autorizado.
- No inventes formatos, API, propiedades de fabricantes, mediciones o normas. Distingue datos reales, estimados y sintéticos; conserva trazabilidad de fuentes, unidades, hipótesis y versión. No declares cumplimiento ni compatibilidad sin evidencia. Las verificaciones finales requieren un profesional competente.
- Integra código ejecutable, pruebas, documentación y entregables reales. No simules módulos inexistentes con placeholders. Registra errores y módulos pendientes. No sobrescribas archivos del anfitrión sin reconciliarlos.

## 2. Arquitectura y modelo común
Adapta la arquitectura del anfitrión a módulos de proyectos, geodesia, topografía, GIS, rutas, LP, RP, RS, LT, mecánica, estructuras, subestaciones, tierra, iluminación, CAD, BIM, interoperabilidad, presupuesto, normativa, reportes, CLI, MCP, API y web. Separar interfaces de motores de cálculo. Utiliza esquema central versionado con identificadores persistentes, CRS horizontal/vertical, unidades SI, fuente y fecha; nodos, tramos, conductores, fases, circuitos, cargas, equipos, geometrías, catálogos y escenarios; validación de conectividad, parámetros, versiones y datos faltantes. Mantener importación/exportación de proyectos, historial, alternativas y registro de cálculos.

## 3. Geodesia y topografía
Usa PyProj/PROJ, GDAL, Rasterio, GeoPandas, Shapely; integra datos autorizados de Copernicus DEM, SRTM, OpenTopography, IGN, GeoIDEP, OSM, RTK, estación total, drones y LiDAR. WGS84 EPSG:4326, UTM 17S/18S/19S EPSG:32717/32718/32719; determinar zona automáticamente; gestionar PSAD56 con operaciones de transformación justificadas; ejes explícitos, precisión, alturas elipsoidales/ortométricas separadas. DMS, azimut, rumbo, distancia geodésica, distancia de cuadrícula y terreno, progresivas, pendiente, deflexión, poligonales y ajuste documentado. Importar CSV/TXT/XYZ/XLSX/GPX/KML/KMZ/GeoJSON/SHP/GPKG/DXF/LandXML/LAS/LAZ con validación de columnas y CRS. Crear MDT/MDS, curvas, TIN, perfiles longitudinales/transversales, interpolación, obstáculos, cruces, accesibilidad y visualización 3D. Registrar resolución y precisión; DEM satelital no sustituye levantamiento de detalle ni verifica distancias de seguridad definitivas.

## 4. Trazado y optimización
Evaluar PYORPS, NetworkX, OSMnx, OnSSET, GISEle y LV Distribution Topology. Implementar Dijkstra, A*, rutas de mínimo costo y árbol de expansión donde proceda. Restricciones obligatorias y penalizaciones configurables: longitud, pendientes, accesos, costos, estructuras, cruces, áreas protegidas, servidumbres, predios, riesgos, pérdidas y ambiente. Validar conectividad y alternativas. Cartografía abierta no constituye verificación legal de servidumbres.

## 5. Línea primaria y transmisión
Priorizar 22.9 kV y niveles configurables; evaluar Mechaphlowers, Stellar y otros candidatos. Catenaria exacta y parabólica con límites, flechas, tensiones, ecuación de cambio de estado, vano regulador/máximo/peso/viento/equivalente, temperatura, viento, hielo cuando aplique, dilatación, fluencia con datos, hipótesis de carga, tabla de tensado, distribución de postes y ángulos, despejes, cruces, retenidas, esfuerzos y perfiles. Transmisión: 60/66/138/220/500 kV configurables, RLC, impedancia/admitancia, modelos de línea corta/media/larga, regulación, corona, aislamiento, OPGW, guarda, apantallamiento, torres, límites térmicos y contingencias. Validar métodos y escenarios ambientales del altiplano con fuentes; no extrapolar reglas sin justificación.

## 6. Red primaria, subestaciones y red secundaria
Usar pandapower y OpenDSS/DSS-Python para flujos de potencia, caídas de tensión, pérdidas, cortocircuitos y análisis desequilibrado donde sean adecuados. RP radial/mallada, alimentadores, derivaciones, trifásica/monofásica/MRT cuando aplique, demanda, ampacidad, transformadores, fusibles, seccionadores, reconectadores, protecciones, reactivos, expansión. RS 220 y 380/220 V u otros sistemas reales configurables, usuarios y viviendas georreferenciados, demanda máxima, diversidad y simultaneidad, balance por fase, neutro, acometidas, medidores, postes, alumbrado, caída por tramo y optimización. SED aérea, monoposte, biposte y compacta; relación, impedancia, pérdidas, capacidad, protecciones, tierra, unifilar, metrados y geometría 3D. Verificar convergencia y comparar motores solo en modelos equivalentes. Implementar catálogos reales con fichas originales.

## 7. Estructuras, tierra y alumbrado
Postes concreto/acero/madera, torres celosía, crucetas, ménsulas, aisladores, retenidas, anclajes y cimentaciones; cargas longitudinales/transversales/verticales, viento, cortante, flexión, torsión, tracción, compresión, rotura, capacidad y estabilidad. Cimentación definitiva requiere geotecnia. Tierra: Wenner, resistividad, ajuste de suelo, electrodos, mallas, resistencia, tensiones de paso/contacto y dimensionamiento térmico con métodos adecuados; no afirmar equivalencia con CDEGS. Alumbrado: montaje, separación, fotometría IES/LDT original, iluminancia, uniformidad y energía; no fabricar archivos de fabricante.

## 8. Normativa y catálogos
Consultar fuentes oficiales vigentes: CNE Suministro y Utilización, DL 25844 y reglamento, Ley de Electrificación Rural, normas DGE LP/RP/RS, OSINERGMIN, Electro Puno y otras concesionarias. Verificar modificaciones y alcance. Cada regla: norma, artículo/tabla, versión, fuente, hipótesis, unidades, fórmula, entrada, resultado y evidencia. Registrar estados cumple/no cumple/no evaluado/no aplica; no inventar límites. Catálogos de AAAC, ACSR, AAC, cobre, autoportante, postes, torres, aisladores, crucetas, retenidas, grapas, conectores, transformadores, seccionadores, pararrayos, reconectadores, fusibles, electrodos, luminarias y medidores: fuente, modelo, fabricante, fecha, propiedades y unidades. Separar datos ficticios.

## 9. CAD/GIS y exportadores por programa
Crear planos vectoriales editables mediante ezdxf, FreeCAD/CadQuery cuando proceda: localización, planta, perfil, planta-perfil, LP/RP/RS, postes, armados, retenidas, subestaciones, tierra, unifilar, detalles, alumbrado y acometidas. Capas, bloques, símbolos, cotas, norte, escala, cajetín, leyenda, coordenadas y materiales. DXF real; DWG solo conversión autorizada. Mantener metadatos CRS. Implementar adaptadores separados y versionados:
- DLT-CAD: puntos XYZ/TXT y otros formatos admitidos por versión, geometría DXF, alineamientos, perfiles, estructuras, vanos, tablas de tensado y plantillas originales si están documentadas; no crear nativos DLT por conjetura.
- DIRED-CAD: DXF, puntos XYZ, geometría RP/RS, estructuras, usuarios, cargas y transformadores según importador; nativos solo con interfaz oficial.
- REDLIN y REDCAD: buscar plantillas originales, columnas, tipos y versiones; generar Excel específico únicamente con evidencia de formato; no confundir Excel genérico con formato compatible.
- PLS-CADD, PLS-POLE y TOWER: terreno XYZ, DXF, KML, alineamientos, estructuras y conductores según manual de versión; no falsificar archivos nativos.
- PowerFactory: DGS y scripts API para barras, líneas, transformadores, cargas, generadores, interruptores, flujo y cortocircuito; PowerFactory Tools/powfacpy según versión instalada y licencia.
- ETAP: Excel/DataX con mapeo de elementos conforme a documentación; verificar versión y licencia.
- OpenDSS: Master.dss, Lines, LineCodes, Transformers, Loads, BusCoords, LoadShapes y Controls si aplican; ejecutar modelo y comprobar convergencia.
- pandapower: JSON, XLSX, Python reproducible y resultados verificados.
- AutoCAD: DXF y SCR; Civil 3D: LandXML validado, puntos CSV, perfiles, alineamientos y superficies; probar importación.
- QGIS: GPKG, SHP completo, GeoJSON, GeoTIFF, QML y proyecto cuando API viable; Google Earth: KML/KMZ; modelos 3D: STEP/STL/OBJ e IFC solo con semántica válida.
- S10: formatos de intercambio oficiales; DIALux: datos fotométricos y geometría admitidos.
Para cada adaptador registrar versión, entrada, salida, campos, CRS, unidades, licencia, dependencias, validación estructural, prueba en software original y limitaciones. Estados: nativo verificado, intercambio verificado, estructura validada, pendiente de importación, experimental, no disponible. Nunca renombrar un formato genérico con extensión propietaria. Los motores comerciales se ejecutan en instalación legítima; no eludir licencias.

## 10. Presupuesto y expediente
Metrados de conductor (distinguir longitud horizontal, inclinada, catenaria y reservas), postes, armados, aisladores, retenidas, excavación, cimentación, SED, acometidas y tierra; cantidades, precios de fuente y fecha, APU, cronograma y valorización; XLSX editable. Memoria descriptiva, cálculos eléctricos/mecánicos/estructurales, demanda, tierra, especificaciones, presupuestos, planos, anexos, catálogos, matrices normativas, resultados y manuales de importación. Usar LaTeX y plantillas existentes del anfitrión, entregar TEX/PDF compilado y fuentes. No generar resultados falsos por completar documentos.

## 11. Nube, CLI, MCP y seguridad
Python, FastAPI y Streamlit u otro frontend del anfitrión; Docker, Codespaces, GitHub Actions, PostgreSQL/PostGIS y almacenamiento de objetos según escala. Separar conectores Windows/licenciados de motores Linux. Procesos con estados y descarga de ZIP, persistencia, autenticación, autorización por proyecto, validación de uploads, cuotas, protección de secretos, límites de tamaño y rutas, registro de errores. No cargar credenciales al repo ni dar permisos ilimitados a agentes.
CLI propuesta (implementar y probar, no asumir existente): project init/validate; coordinates transform; terrain import/profile; route optimize; line mechanical; network powerflow/shortcircuit; structures verify; export dltcad/diredcad/redlin/redcad/plscadd/opendss/powerfactory/etap/autocad/qgis; report generate; package build. MCP con SDK original, esquemas de entrada/salida, permisos y acceso acotado a proyecto; permitir lectura, cálculos, exportaciones y reportes. No publicar servidor inseguro.

## 12. Validación y entrega
Pruebas unitarias, integración y regresión: PROJ y casos geodésicos, perfiles, catenaria, cambio de estado, esfuerzos, IEEE y casos eléctricos documentados, equilibrio/desequilibrio, cortocircuito, metrados, DXF relectura, GIS, XML/ZIP, modelos DSS/pandapower y compilación TEX. Comparación con cálculos analíticos, manuales y software original cuando disponible; documentar tolerancias, errores, convergencia y límites. Rechazar datos incompletos para resultados definitivos. Crear demo sintética Puno 22.9 kV, LP/RP/SED/RS, usuarios, tierra y alumbrado, marcada sintética. No fingir mediciones ni aprobación.

Generar un ZIP por proyecto con datos autorizados y procesados, coordenadas, terreno, planos, modelos, cálculos, catálogos, metrados, presupuesto, expediente, manuales, manifest, versiones, fuentes y SHA256; separar carpetas por software de destino. No incluir archivos vacíos o ficticios; registrar formatos no disponibles. Crear README, AGENTS/CLAUDE según corresponda, THIRD_PARTY_SOURCES, THIRD_PARTY_LICENSES, INTEROPERABILITY_MATRIX, NORMATIVE_SOURCES, VALIDATION_REPORT, ARCHITECTURE, CHANGELOG, pyproject, Dockerfile, compose, .env.example y CI. Respetar licencia existente; no inventar una para terceros.

## 13. Orden de implementación y criterios de aceptación
1. Auditar anfitrión, verificar fuentes y fijar dependencias. Integrar el núcleo seed y ejecutar sus pruebas.
2. Modelo central, coordenadas, GIS y terreno; ejemplo reproducible.
3. LP, rutas y mecánica con casos de referencia.
4. RP, SED y RS con convergencia y verificación.
5. CAD e interoperabilidad por versión, archivos de prueba y manuales.
6. Metrados, presupuestos y expedientes; módulos avanzados de LT, estructuras, tierra y alumbrado.
7. CLI/MCP y nube con seguridad; pruebas y documentación.
8. ZIP final con resultados reproducibles y evidencias.
Trabaja por incrementos comprobables. Ejecuta lo viable con herramientas disponibles, no te limites a presentar el plan. Si un módulo no se puede validar, informa la limitación exacta y conserva lo operativo. No afirmes que toda la plataforma está terminada hasta satisfacer las pruebas de aceptación correspondientes.
