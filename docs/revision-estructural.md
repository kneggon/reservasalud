# Revisión estructural adicional de ChatGPT (Codex) · D7

**Autoría y alcance.** ChatGPT (Codex) redactó este informe el 28 de diciembre de 2026 con la revisión [E8](evidencias/lab2/E8_revision-ia.md) ya disponible. Es una segunda lectura asistida y queda pendiente la autoevaluación de Kilian. Los números de línea de la columna «Origen» se refieren a [ServicioCitas en la versión inicial](https://github.com/kneggon/reservasalud/blob/245e606/src/citas_api/servicio_citas.py).

## F.1 · Hallazgos sobre el diseño original

[E5](evidencias/lab2/E5_20261228T164541Z.txt) sitúa la complejidad ciclomática de `reservar` en 13 y la de `cancelar` en 5. El método de reserva concentra dos decisiones que conviene separar. La clínica decide si admite una hora de inicio y la infraestructura determina cómo se guarda y comunica la cita.

| Principio o defecto | Origen | Severidad | Comentario de revisión |
|---|---|---|---|
| Responsabilidad única (SRP) | [67–141](https://github.com/kneggon/reservasalud/blob/245e606/src/citas_api/servicio_citas.py#L67-L141) | Alta | **issue (blocking):** Cambiar el horario de consulta obliga a editar el mismo método que escribe la cita y construye el correo. Extraer las reglas de horario al dominio y delegar la persistencia y el envío en adaptadores. Conservar la elección del primer profesional disponible. |
| Inversión de dependencias (DIP) | 30–38, 153–155 y 172 | Media | **issue (blocking):** El constructor crea las tablas y la cancelación lee dos veces el reloj real. Así resulta difícil repetir el instante exacto de las 24 horas. Inyectar repositorio, reloj y notificador, y tomar una sola lectura por operación. |
| Duplicación de la regla de duración (DRY) | 15 y 88–91 | Media | **suggestion (non-blocking):** El catálogo publica las duraciones del diccionario, pero la reserva asigna 30 minutos a cualquier especialidad distinta de cardiología. Una nueva consulta de 60 minutos quedaría mal calculada. Usar el mismo diccionario para calcular el fin y probar que coincide con el catálogo. |
| Acoplamiento a HTTP | 69–87, 110–111 y 149–158 | Media | **suggestion (non-blocking):** Una cancelación desde un proceso por lotes también tendría que manejar excepciones de FastAPI. Definir errores de dominio y traducirlos en la ruta HTTP, manteniendo el código y el detalle de cada rechazo. |

## F.2 y F.3 · Contraste de las observaciones de E8

El informe original se conserva íntegro en [E8](evidencias/lab2/E8_revision-ia.md). La columna de prueba distingue lo visible en el código original de las verificaciones posteriores. La numeración coincide con la de E8.

| Nº y observación | Clasificación | Prueba y alcance |
|---|---|---|
| 2 · Dos reservas pueden solaparse | Correcto | Las líneas 99–109 comparan el comienzo de las citas. En [E6](evidencias/lab2/E6_20261228T193754Z.txt) pasa `test_cardiologia_admite_dos_citas_solapadas_con_la_misma_profesional`. La prueba documenta la conducta que continúa en seguimiento en el [issue #5](https://github.com/kneggon/reservasalud/issues/5). |
| 6 · La clase tiene varios motivos para cambiar | Correcto | En las líneas 40–65 crea el esquema, en 82–91 aplica reglas de agenda y en 121–133 gestiona el aviso. La complejidad de E5 orienta la revisión. Estas tres responsabilidades justifican el diagnóstico. |
| 7 · El reloj y la base de datos dificultan aislar la cancelación | Correcto | Las líneas 35–38 inicializan la infraestructura y las líneas 153 y 155 consultan el reloj. El [caso de uso posterior](https://github.com/kneggon/reservasalud/blob/77141ec/src/citas_api/aplicacion/citas.py#L37-L54) recibe sus dependencias y toma una lectura para validar. |
| 8 · La lógica expresa rechazos con excepciones HTTP | Correcto | Las líneas 149–158 distinguen cita inexistente, cita cancelada y plazo insuficiente. La [tabla de traducción posterior](https://github.com/kneggon/reservasalud/blob/77141ec/src/citas_api/api/app.py#L22-L27) concentra los códigos 404, 409 y 422. E6 verifica el 404 de una cita inexistente. |
| 9 · La duración se mantiene en dos sitios | Correcto | [El catálogo original](https://github.com/kneggon/reservasalud/blob/245e606/src/citas_api/main.py#L24-L26) recorre `DURACIONES`. Las líneas 88–91 del servicio repiten los minutos. En el [modelo posterior](https://github.com/kneggon/reservasalud/blob/77141ec/src/citas_api/dominio/modelos.py#L62-L73) el cálculo ya consulta esa tabla. |
| 10 · El cierre del cliente SMTP depende del éxito del envío | Correcto | Las líneas 131–133 y 172–174 llaman a `quit()` después de `send_message()`. Una excepción interrumpe esa secuencia. El [adaptador posterior](https://github.com/kneggon/reservasalud/blob/77141ec/src/citas_api/adaptadores/notificador_smtp.py#L10-L17) delimita la conexión con un gestor de contexto. |
| 11 · Registrar avisos pendientes y reintentarlos | Discutible | Las líneas 112–133 y 159–174 confirman que el aviso sale después de la transacción. E6 comprueba envíos y cancelaciones normales. Falta una prueba de caída de la pasarela y un requisito de entrega diferida para justificar una cola con reintentos. |
| 12 · El umbral de cancelación incluye las 24 horas exactas | Correcto | La comparación de la línea 155 es estricta. [La prueba parametrizada](https://github.com/kneggon/reservasalud/blob/d456df0/tests/unit/test_casos_de_uso.py#L227-L248) verifica estado y avisos. En [E10b](evidencias/lab2/E10b_20261228T193740Z.txt) pasan los tres casos de 24 h 01 min, 24 h exactas y 23 h 59 min. Solo el último se rechaza. |
| 14 · El encadenamiento de excepciones es implícito | Correcto | Las líneas 76–79 convierten el error de fecha sin `from`. El [modelo posterior](https://github.com/kneggon/reservasalud/blob/77141ec/src/citas_api/dominio/modelos.py#L46-L51) conserva explícitamente la causa con `from exc`. |
| 15 · Preferir cadenas formateadas en los avisos | Discutible | Las líneas 127–130 y 168–170 combinan concatenación y formato de fecha. La elección de sintaxis es de estilo. Para aceptar el cambio importa preservar el texto que recibe el paciente. La [prueba del aviso de reserva](https://github.com/kneggon/reservasalud/blob/d456df0/tests/unit/test_casos_de_uso.py#L64-L79) permite comprobar el contenido. |

## Resultado de la comparación

En [E9](evidencias/lab2/E9_20261228T193755Z.txt) las 32 pruebas de caracterización pasan tras retirar el servicio original. [E10b](evidencias/lab2/E10b_20261228T193740Z.txt) registra 37 unitarias sin contenedores en ejecución. La conservación del comportamiento incluye el solapamiento documentado. Cambiar esa regla requiere decidir primero qué intervalos acepta la clínica y actualizar sus pruebas en un cambio funcional separado.
