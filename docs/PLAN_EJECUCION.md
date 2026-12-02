# Plan de ejecución para Codex / Claude Code u otro agente

Trabajar por incrementos; no ejecutar todo el PROMPT_MAESTRO en una única tarea. Antes de empezar, integrar esta carpeta en rama local y correr tests de ambos núcleos. Cada etapa se cierra con evidencia, comparación independiente, revisión de cambios y registro de limitaciones.

| Orden | Capacidad | Criterio de aceptación | Estado v0.2 |
|---|---|---|---|
| 0 | Auditoría anfitrión | inventario y tests LP, compatibilidad de dependencias, sin regresiones | pendiente clon |
| 1 | Modelo RP/SED/RS común | ejemplos reproducibles y validación de árboles, CRS y relación de tensión | inicial probado |
| 2 | Flujo AC y fases | comparar pandapower y DSS-Python con caso equivalente; verificar P/Q y balance | pendiente |
| 3 | Catálogo electromecánico | fichas con unidades, fecha, fabricante y trazabilidad; separar datos ficticios | pendiente |
| 4 | Mecánica RP/RS | catenaria, cambio de estado, viento, poste, retenida y cimentación; casos manuales | flecha preliminar existente |
| 5 | Planos CAD y GIS | planta, perfil real, cajetín, armados paramétricos, unifilar completo, validación DXF | geometría y esquema preliminar |
| 6 | Metrados y presupuesto | BOM por armado, APU, planilla, fórmulas Excel y conciliación | fórmula presupuesto inicial |
| 7 | Normativa | transcribir reglas con artículo/tabla, vigencia y contexto; tests de frontera | referencias catalogadas |
| 8 | Expediente RP/RS | volúmenes Word/PDF/Excel/DXF y control documental con pendientes explícitos | HTML/CSV/ZIP preliminar |
| 9 | Interoperabilidad | probar importación real por versión; adaptadores DLT/DIRED/REDCAD/S10 | formatos abiertos solamente |
| 10 | UX y agente | CLI estable, API local/MCP opcional, GUI, permisos y logs; sin secretos | CLI inicial |
| 11 | Validación profesional | RP y RS completos, mediciones, casos adversos, revisión por ingeniero | pendiente |

## Orden de uso del agente de pago
Abrir el repositorio local en el agente. Entregarle `AGENTS.md` y `CLAUDE.md` en la carpeta electrogrid. Solicitar un incremento concreto, por ejemplo: "Implementa etapa 2, primero caso sintético equilibrado de comparación. Conserva APIs previas y documenta diferencias, fuentes, versiones, pruebas y límites. No publiques ni modifiques main". Dar permisos mínimos necesarios para ejecutar tests y editar una rama. No dar credenciales en prompts ni `.env` versionados. Mantener la biblioteca de terceros fuera del checkout público. Usar servicios o herramientas de pago solo si el usuario autoriza su instalación, licencia, costo y transferencia de datos. No es necesario usar una API de IA para ejecutar el núcleo.
