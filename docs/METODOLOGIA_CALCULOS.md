# Metodología RP / RS / LP / SED
Modelo RS: Chilla, Vol. II. RP: propuesta complementaria, no transcripción de memoria ausente. Fórmulas del código son relaciones de ingeniería aproximadas, no valores límite oficiales. SI; tensión fase-fase en trifásico, fase-neutro en cargas monofásicas.

| Cálculo | Relación / método | Entradas y limitaciones |
|---|---|---|
| Demanda | P = suma(n·W·fs)/1000; Q=P tan acos(fp) | Calificación y simultaneidad justificadas por estudio; AP separado |
| Horizonte | Pn=P0(1+g)^n | Estudio poblacional y cargas productivas |
| Cuadro de cargas | P,Q por fase, S=√(P²+Q²) | Reparto real, no sustituir cargas desconocidas |
| Corriente | I=S/(√3 V); neutro por suma fasorial | Unidades VA y V; armónicos no incluidos |
| Caída | ΔV=√3 I L(R cosφ+X sinφ) | Trifásico equilibrado; en monofásico 2 hilos iguales, factor 2; L km |
| Pérdidas | 3 I² R L; energía=perdida pico·horas·factor | Modelo aproximado |
| Transformador | S requerida, reserva declarada y catálogo | Verificar altura, temperatura, impedancia, sobrecarga, pérdidas y regulación |
| Cortocircuito | Icc=V/(√3 abs(Z)); Ztr=uk·V²/S | uk en p.u.; impedancias referidas al mismo lado. Falta secuencia cero y corriente mínima |
| Protección | Comparar carga, ampacidad, falla mínima/máxima, poder de corte, selectividad | Requiere curvas TCC, fusibles y reconectadores reales; pendiente motor |
| Aislamiento | Tensión máxima, BIL, línea fuga, contaminación, altitud | Catálogos, CNE y norma específica; no asumir factor fijo |
| PAT | Varilla aislada, suelo homogéneo | Resistividad medida; tensiones paso/contacto y malla requieren análisis específico |
| Alumbrado | Emed=N·Φ·CU·FM/A; E punto=I(γ,C)·h/(h²+d²)^(3/2) | Método lúmenes preliminar; IES/LDT, clase vía, malla, uniformidad y deslumbramiento obligatorios para verificación según caso |
| Mecánica | Catenaria a=H/w; f=a(cosh(L/2a)-1) | Vano nivelado, peso uniforme; caso desnivel y viento requieren modelo más amplio |
| Cambio estado | w²L²/(24H²)−H/EA; compatibilidad térmica | Aproximación parabólica, elasticidad lineal sin creep; probar hipótesis de clima y rotura |
| Viento | q·d·Cd | Presión y coeficiente de norma aplicable, no asumir valores |
| Ángulo | 2T sin(θ/2) | Tensiones iguales; sumar vectores de cada cable en caso general |
| Poste | Σ momentos de fuerzas horizontales | Falta resistencia de poste, carga última, combinación, factor seguridad y viento poste |
| Retenida | T=Fh/cos(ángulo al suelo) | Falta anclaje, suelo, resistencia cable y herrajes |
| Cimentación | q=F/A solo presión media | No es dimensionamiento; EMS, vuelco, deslizamiento, capacidad portante y levantamiento pendientes |
| Metrados | Σ cantidad de armados × BOM | Validar unidades, desperdicio, longitud y catálogo |
| Presupuesto | suministro, montaje, transporte, GG, utilidad, IGV | Bases de porcentaje explícitas, precios con fecha; APU detallado pendiente |

## Secuencia de diseño
Factibilidad → levantamiento de campo → mercado eléctrico → red y SED → cálculo por circuito → mecánica y distancias → alumbrado → protecciones/PAT → selección de armados → metrados → planos → costos → revisión cruzada. Los documentos deben compartir identificadores de poste, tramo, circuito, SED y material. No se emite proyecto constructivo si existen pendientes críticos.
