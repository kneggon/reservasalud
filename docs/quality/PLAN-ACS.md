# Plan de ACS · ReservaSalud · v0.1

**Propuesta técnica redactada por ChatGPT (Codex).** Uso de IA declarado conforme a D7. Pendiente de revisión humana. Los resultados de la rama del [PR #16](https://github.com/kneggon/reservasalud/pull/16) se distinguen de los de la versión publicada.

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 0.0 | — | Equipo docente | Plantilla inicial |
| 0.1 | 28/12/2026 | ChatGPT (Codex) | Requisitos, controles, mediciones y riesgos de citas-api |

## 1. Propósito, alcance y contexto

ReservaSalud gestiona citas de clínicas privadas en España. El alcance comprende la API de reserva, cancelación e historial que utilizan pacientes y personal de recepción, la persistencia en PostgreSQL y el envío de avisos. El piloto combina una deuda estimada baja (36 minutos sobre 431 líneas) con una concentración de riesgo en el servicio de citas. Acumula diez cambios y la función de reserva alcanza una complejidad ciclomática de 13. El primer objetivo es poder cambiar una regla sin alterar el historial ni duplicar avisos.

### Requisitos de calidad según ISO/IEC 25010:2023 y GQM

| ID y atributo | Objetivo | Pregunta | Métrica y umbral propuesto | Fuente y motivo |
|---|---|---|---|---|
| RC-1 · Seguridad, confidencialidad | Proteger los datos de las citas | ¿Quedan hallazgos graves fuera de plazo? | 0 altos o críticos vencidos según §8 | Semgrep, Trivy, Sonar e incidencias. Las siete vulnerabilidades iniciales exigen clasificar cada hallazgo antes de cerrar la versión. |
| RC-2 · Mantenibilidad, modularidad | Aislar el dominio | ¿Se filtran dependencias técnicas? | 0 contratos rotos de 3 | `lint-imports`. E11a muestra que un solo cambio puede romper dos contratos. |
| RC-3 · Mantenibilidad, capacidad de prueba | Probar las reglas sin servicios | ¿Puede ejecutarse la base unitaria con los contenedores parados? | 100 % de las unitarias superadas, al menos 37 casos | E10b. El mínimo protege el conjunto ya ejecutado. Los cambios de recuento requieren justificar qué cobertura se conserva. |
| RC-4 · Capacidad de interacción, protección frente a errores | Evitar reservas inválidas | ¿Se rechazan las tres entradas inválidas de B.3 sin efectos? | 3 de 3 con HTTP 422, 0 citas y 0 avisos | [Bitácora](../lab2-bitacora.md), sesión 1. Los casos cubren especialidad, calendario e intervalo. |
| RC-5 · Fiabilidad, disponibilidad | Mantener operativa la reserva | ¿Cuántas peticiones elegibles obtienen respuesta válida en 30 días? | ≥ 99,5 % mensual. Excluir errores de entrada y conflictos de negocio documentados. Contar tiempos agotados y 5xx como fallos. | Lab 5, panel de solicitudes. Objetivo inicial de como máximo 5 fallos por 1.000 solicitudes válidas, pendiente de contrastar con tráfico real. |

## 2. Marco normativo

- [RGPD, arts. 5, 6, 9 y 32](https://eur-lex.europa.eu/eli/reg/2016/679/oj/spa). Una cita vinculada a una especialidad puede revelar información de salud. Documentar la base jurídica y la excepción aplicable antes de tratar datos reales. Usar identidades sintéticas en pruebas y asistentes, registrar códigos de error e identificadores de correlación y excluir teléfonos, historiales y cuerpos de petición de los registros.
- [NIS2, arts. 2 y 21 y anexo I](https://eur-lex.europa.eu/eli/dir/2022/2555/oj/spa). Siguiendo el análisis de alcance de la Práctica 2, distinguir a la clínica de su proveedor SaaS. Verificar actividad, tamaño, excepciones y normativa nacional aplicable a cada entidad. En la relación de suministro, pactar aviso de incidentes y trazabilidad de dependencias. El caso no acredita una obligación directa para este proveedor.
- [ENS, art. 2](https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191#a2). El piloto privado no acredita un contrato público. Revisar el alcance si se presta servicio a una administración.
- [Reglamento de IA, art. 6](https://ai-act-service-desk.ec.europa.eu/es/ai-act/article-6) y [anexo III](https://ai-act-service-desk.ec.europa.eu/es/ai-act/annex-3). El Tema 3 parte de riesgo mínimo para sugerir horas libres. En el Lab 3 revisar la finalidad prevista, la posibilidad de rechazo y el impacto sobre el acceso a la atención. Si el sistema realiza triaje de urgencias, detener su incorporación y reevaluar la clasificación.

## 3. Organización y roles

R ejecuta, A asume la decisión, C participa en la consulta e I recibe información.

| Actividad | Autor · kneggon | Revisor · asuarez68 | Profesor · Tech Lead |
|---|---|---|---|
| Implementar y documentar | R/A | C | I |
| Revisar el último cambio del PR | C | R/A | I |
| Aprobar el plan y sus excepciones | R | C | A |
| Preparar la versión y sus evidencias | R | C | A |

El [CODEOWNERS propuesto](https://github.com/kneggon/reservasalud/blob/84a4c33/.github/CODEOWNERS) cubre el repositorio. La aprobación corresponde a un propietario distinto del autor.

## 4. Objetivos de calidad · Lab 5

Fijar el indicador, validar la población de RC-5 y medir el presupuesto de error. Con cero solicitudes, informar «sin muestra».

## 5. Estándares y Definition of Done

Cada PR aborda un motivo, enlaza su incidencia, usa Conventional Commits y explica cómo verificar y revertir el cambio. Exigir las pruebas de caracterización en verde o documentar y aprobar el cambio de comportamiento. Comprobar G0 a G3, resolver las conversaciones, adjuntar la evidencia original y actualizar los registros de decisiones y [uso de IA](../lab2-ia.md). La delegación de commits y la generación de este plan son desviaciones declaradas. La revisión personal sigue siendo necesaria.

## 6. Estrategia de pruebas

Las 37 unitarias comprueban reglas y efectos con dobles. Los 32 casos de caracterización cubren el contrato previo y la separación de parámetros. La suite combina pruebas de integración con PostgreSQL y Mailpit y una comprobación con conexión simulada. Reservar la prueba completa por HTTP para los recorridos críticos de reserva y cancelación. En E10a la media por caso fue de 3,5 ms frente a 87,0 ms. Añadir primero los límites al nivel unitario y conservar al menos una prueba integrada por efecto externo. En el Lab 3 medir cobertura de ramas y mutación.

## 7. Quality gates

| Control y estado | Criterio | Umbral | Acción | Responsable | Evidencia |
|---|---|---|---|---|---|
| G0 · En implantación | Formato, secretos y arquitectura | 0 fallos de hooks | Bloquear commit local | Autor | E12a y E12b, copia efímera |
| G1 · En implantación | Build, Ruff, contratos, pytest, SAST y SCA | 3 trabajos correctos, 0 hallazgos bloqueantes | Bloquear fusión | Autor | E13a, E13b y E14a |
| G2 · En implantación | Código nuevo en SonarQube Cloud | Resultado «Passed» de Sonar way | Bloquear fusión | Autor | E13b, control G2 |
| G3 · En implantación | Revisión de propietario sobre la última subida | ≥ 1 aprobación válida, 0 conversaciones abiertas y 4 controles verdes con rama al día | Bloquear fusión | Revisor | Regla de main. E14b y E14c pendientes |
| G4 · Planificado, Lab 4 | Procedencia de imagen | 100 % de imágenes firmadas y verificadas con inventario de componentes | Bloquear despliegue | Autor | Registro de firma e inventario |
| G5 · Planificado, Lab 3 | Calidad de las pruebas de reglas | 0 mutantes críticos supervivientes sin justificar | Avisar y abrir incidencia | Revisor | Informe de mutación |
| G6 · Planificado, Lab 5 | Disponibilidad de reserva | RC-5 y presupuesto mensual disponible | Detener promoción si se agota | Tech Lead | Panel y registro del despliegue gradual |

Los límites de G0 a G2 conservan resultados ya alcanzados en el PR. G3 exige una segunda persona por la concentración observada en §12. G4 evita desplegar artefactos de origen desconocido. G5 empieza como aviso hasta tener una línea base de mutación. G6 se calibrará con el tráfico del piloto.

## 8. Seguridad y cadena de suministro

Desde la detección, abrir una incidencia privada con severidad, propietario, fecha límite y comprobación de cierre. Esta propuesta fija 24 horas para críticas, 7 días para altas, 30 días para medias y 90 días para bajas. El plazo de altas figura en la regla Semgrep del laboratorio. Los demás son objetivos provisionales que deben contrastarse con el Tema 3, §3.8.4, pág. 155. Ante exposición de datos, contener de inmediato y escalar al responsable del servicio.

Gitleaks revisa secretos y Semgrep analiza el código. Trivy bloquea hallazgos altos o críticos con corrección disponible. Revisar también los que carezcan de corrección y exigir aceptación de riesgo con vencimiento. Mantener versiones fijadas, acciones por SHA y seguimiento de Dependabot. E13a registró cuatro hallazgos altos de una sola dependencia. Tras retirarla, E13b verificó los cuatro controles. En el Lab 4 incorporar el inventario de componentes y la verificación de imagen.

## 9. Despliegue y gestión de cambios · Lab 4

Definir promoción por GitOps, trazabilidad de imagen y retorno a la última revisión verificada.

## 10. Observabilidad e incidentes · Lab 5

Separar errores técnicos, rechazos de negocio y avisos pendientes sin registrar datos clínicos.

## 11. Fiabilidad y resiliencia · Lab 5

Medir el efecto de interrumpir las notificaciones después de confirmar una reserva y comprobar la recuperación sin duplicados.

## 12. Métricas e informes

La línea base procede de E4 y E5 sobre `78191d1` y de los 15 commits hasta `lab2-inicio`. La última columna queda reservada al cierre de J.1. Cada valor requiere una medición de la revisión candidata.

| Indicador | Base 0.9 | Medición intermedia | v1.0.0 |
|---|---|---|---|
| Líneas de código | 431 | — | |
| Mantenibilidad | A | — | |
| Deuda técnica | 36 min | — | |
| Ratio de deuda | 0,3 % | — | |
| Vulnerabilidades en Sonar | 7 | — | |
| Puntos críticos de seguridad | 0 | — | |
| Duplicación | 0,0 % | — | |
| V(G) máxima | 13 en reservar | 6 en _validar_inicio, ensayo local | |
| Archivo con más cambios | servicio_citas.py, 10 | Retirado en E9 | |
| Concentración de conocimiento | 8 de 10 cambios de una persona | Dos propietarios propuestos | |
| Mensajes convencionales | 4 de 15 | — | |
| Casos de prueba | 1 de ejemplo | 32 de caracterización y 37 unitarios | |

El reparto 8/2 indica concentración. El escenario del piloto describe una única persona con dominio completo del servicio, lo que permite estimar un bus factor de 1. El historial por sí solo no mide esa capacidad. Para el cierre repetir Ruff con C901, medir Sonar sobre main y contrastar el recuento con pytest. Los hallazgos SCA y las vulnerabilidades de Sonar son indicadores distintos.

## 13. Riesgos

| Riesgo | Probabilidad | Impacto | Mitigación y seguimiento |
|---|---|---|---|
| Salida de la persona que conoce el servicio | Alta | Alto | Revisión cruzada y demostración de un cambio por una segunda persona antes del cierre |
| Solapamiento de citas | Alta | Alto | Seguir [#5](https://github.com/kneggon/reservasalud/issues/5) y probar intervalos con duraciones distintas además del instante de inicio |
| Cita confirmada con fallo de notificación | Media | Alto | Registrar el aviso pendiente, reintentar con identificador estable y comprobar que no se duplica |
| Dependencia innecesaria con alertas altas | Media | Alto | Justificar nuevas dependencias y comparar el análisis de cada PR con el anterior |

## 14. Mejora continua y revisión

Revisar el plan al final de cada laboratorio y tras incidentes graves o cambios de arquitectura. El autor propone el ajuste mediante PR, el revisor deja un comentario convencional y el autor documenta la respuesta. El Tech Lead valida los cambios de criterio. Conservar el historial en Git y vincular cada medición al [índice de evidencias](../evidencias/lab2/INDICE.md). Si cambia el commit revisado se repite la aprobación.
