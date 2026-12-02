# Matriz de interoperabilidad
| Destino | Formatos objetivo | Estado inicial |
|---|---|---|
| AutoCAD | DXF R2010, SCR, DWG vía conversor autorizado | DXF generado y releído con ezdxf; aplicación original pendiente |
| QGIS | GeoJSON, GPKG, SHP, GeoTIFF | GeoJSON generado; restantes pendientes |
| Google Earth | KML, KMZ | Generados y comprobados como XML/ZIP; aplicación pendiente |
| Civil 3D | CSV, LandXML, DXF | CSV y DXF genéricos; perfil de importación pendiente |
| DLT-CAD | XYZ, DXF, KML, plantillas de versión | Datos genéricos solamente; importación y proyecto nativo pendientes |
| DIRED-CAD | XYZ, DXF y plantillas documentadas | Datos genéricos solamente; importación pendiente |
| REDLIN / REDCAD | plantillas originales de versión | Pendiente |
| PLS-CADD | XYZ y geometrías según documentación de versión | XYZ genérico; importación pendiente |
| PowerFactory | DGS y Python API | Pendiente; requiere instalación/licencia |
| ETAP | Excel/DataX según versión | Pendiente; requiere licencia |
| OpenDSS | DSS | Pendiente |
| pandapower | JSON, XLSX | Pendiente |
| FreeCAD | STEP, STL | Pendiente |
| S10 | plantillas oficiales | Pendiente |
| DIALux | formatos documentados; IES/LDT originales | Pendiente |

No renombrar formatos genéricos como extensiones propietarias. Obtener manuales y plantillas oficiales para la versión del usuario. Probar la importación real antes de declarar compatibilidad. Cada adaptador debe registrar versión, licencia, campos, unidades, CRS, mapeos y evidencia de prueba. Los archivos XYZ incluidos son puntos de nodos sintéticos, no topografía levantada.
