# Validación, alcance y hoja de ruta

## Caso Chilla (fuente: expediente aportado por el usuario)
- Vol I, memoria descriptiva, pp. 1–3: tensiones, altitud, población, longitudes, postes y Scc fuente.
- Vol II, pp. 1–2: factores y resistencias de conductores; sección de dimensionamiento de SED: demanda y potencia calculada.
- Vol V, `01. RG.pdf`, p. 1: presupuesto RP y RS. Se reproducen totales separados con redondeo monetario de dos decimales; el total combinado publicado difiere un céntimo de la suma de los dos componentes redondeados. No alterar originales.
- R(T): 0.641 × 1.072 = 0.687152 Ω/km frente a 0.686 de la tabla. Registrar discrepancia; tolerancia de comparación documental 0.002 Ω/km. La fórmula se prueba también independientemente.
- La memoria dice fuera de concesión en 1.3 y dentro en 1.4. El factor de potencia 0.9 general y 1.0 para servicio particular requieren aclaración. No adoptar automáticamente los límites del expediente.
- Las pruebas de red radial son sintéticas, no una reproducción de todos los circuitos Chilla. No se han extraído las entidades DWG ni recalculado sus libros Excel.

## Módulos siguientes
| Módulo | Criterios | Estado |
|---|---|---|
| RP | demanda SED, ampacidad, flujo, caída, cortocircuito, aislamiento por altitud, protecciones | cálculo preliminar parcial |
| RS | reparto fases, neutro, AP, acometidas, caída, pérdidas y ampacidad | cálculo equilibrado parcial |
| Mecánica | ecuación de cambio de estado, viento/hielo, tensiones, postes, retenidas, cimentación | solo flecha parabólica |
| PAT | resistividad medida, resistencias, tensiones de paso y contacto | solo varilla aproximada |
| CAD/GIS | nodos/tramos, geometría, armados, capas y planos DXF | pendiente; DWG originales locales |
| Costos | metrados, suministro, montaje, transporte, GG, utilidad, IGV y APU | resumen monetario implementado; APU pendiente |
| Expediente | I memoria; II cálculos; III suministro; IV montaje; V costos; VI armados; VII planos; VIII estudios | plantilla lógica; generación pendiente |

## Criterios de aceptación
Verificar unidades, procedencia y versión de cada parámetro; casos independientes; sensibilidad; comparación con software de flujo y expedientes aprobados; revisión de cargas desbalanceadas y neutro; comprobación de ampacidad, temperatura, altura, distancias, esfuerzos y protecciones. No declarar conformidad hasta revisar todas las normas vigentes aplicables.
