ChatGPT (Codex) · 22/12/2026 · chat · revisión de lab2-inicio (245e606)

# Revisión de `src/citas_api/servicio_citas.py` · ReservaSalud 0.9

**Dictamen del PR.** Solicitaría cambios antes de publicar esta versión. La prioridad es aislar el historial de cada paciente. También separaría la refactorización de los cambios en las reglas de reserva para que cada diferencia de comportamiento tenga su propia prueba.

He revisado el código fuente del commit indicado y he consultado las rutas de `main.py` y la prueba de ejemplo. Las referencias siguientes corresponden al archivo del servicio en ese commit. La revisión es estática. Los casos que propongo aún requieren ejecución.

## Seguridad y corrección

1. **Líneas 176–184 · Seguridad de consultas, CWE-89 · Alta.** `historial` elimina espacios y después intercala el teléfono en el texto SQL. Eliminar espacios no asegura que PostgreSQL trate el valor como un dato. Usaría un literal fijo con `WHERE telefono = :t ORDER BY inicio` y pasaría `{"t": tel}` como segundo argumento de `conn.execute`. Verificaría el aislamiento entre dos pacientes ficticios, también al consultar una cadena con comillas que no figure en la tabla.

2. **Líneas 98–109 · Integridad de la agenda · Alta.** La consulta de disponibilidad compara únicamente la hora de inicio. Una cardiología a las 10:00 dura hasta las 10:45. Otra a las 10:15 puede recaer en la misma profesional. Fijaría primero ese resultado con una prueba de caracterización. En un cambio funcional posterior, acordaría con la clínica si se deben impedir los solapamientos y permitir las citas contiguas. Probaría por separado los inicios a las 10:15 y a las 10:45.

3. **Líneas 49–57 y 93–119 · Atomicidad de la asignación · Alta.** La consulta de disponibilidad y el alta comparten una transacción, pero el esquema mostrado carece de una restricción que impida dos reservas activas del mismo profesional con idéntico inicio. Dos peticiones simultáneas podrían elegirlo antes de que se confirme la primera. Para preservar la regla actual estudiaría un índice único parcial sobre `(profesional_id, inicio)` para citas activas. Habría que gestionar el conflicto y volver a buscar un profesional libre. Probaría el caso con dos conexiones reales. Esta medida por sí sola no resolvería los solapamientos con horas de inicio distintas.

4. **Líneas 76–81 · Contrato de fecha y hora · Media.** `datetime.fromisoformat` admite valores con desplazamiento horario. Si lo llevan, la comparación posterior con `datetime.now()` sin zona puede lanzar `TypeError`, fuera del bloque que captura `ValueError`. Acordaría si la API trabaja con hora local de la clínica o instantes con zona. Si solo admite hora local, rechazaría explícitamente las entradas con desplazamiento mediante un error de validación y añadiría ambos formatos a la suite.

5. **Líneas 73–75, 124 y 165 · Validación de entrada · Media.** `lstrip("+")` elimina todos los signos iniciales. Un teléfono con dos signos puede superar la validación y quedar almacenado con ambos, aunque el destinatario del SMS se construye sin ellos. Confirmaría el formato admitido, caracterizaría los casos con cero, uno y dos signos y propondría en otro PR admitir un único prefijo opcional. Aplicaría el mismo criterio al guardar y al consultar.

## Diseño y fiabilidad

6. **Líneas 29–65, 67–141 y 143–174 · Responsabilidad única, SRP · Media.** Un ajuste de horario, un cambio de esquema y una modificación de la pasarela obligan a editar la misma clase. Separaría la creación del esquema y la persistencia en un adaptador SQL, las validaciones en funciones de dominio y el envío en un adaptador SMTP. El caso de uso conservaría la selección ordenada del primer profesional disponible.

7. **Líneas 30–38, 80, 131, 153–155 y 172 · Inversión de dependencias, DIP · Media.** Construir el servicio ya implica acceder a la base de datos. Para comprobar una cancelación, además, el código lee el reloj real dos veces. Inyectaría un repositorio, un notificador y un reloj desde la raíz de composición. Leería una sola vez la hora de cada operación. Un repositorio en memoria, un espía de avisos y un reloj fijo permitirían comprobar las reglas sin conexiones externas.

8. **Líneas 12, 69–87, 110–111 y 149–158 · Separación entre negocio y transporte · Media.** La lógica de citas expresa los rechazos mediante `HTTPException`. Para reutilizarla desde otro proceso habría que conocer FastAPI. Definiría excepciones propias para datos inválidos, falta de disponibilidad, cita inexistente y operación no permitida. En la API las traduciría a 422, 409, 404 y 409, respectivamente. Conservaría el mensaje y el orden de validación cuando concurran varios errores.

9. **Líneas 15 y 88–91 · Fuente única de verdad, DRY · Media.** `DURACIONES` alimenta el catálogo de especialidades, pero la reserva vuelve a elegir entre 45 y 30 minutos. Una cuarta especialidad de 60 minutos podría anunciarse correctamente y reservarse por 30. Calcularía `fin = inicio + timedelta(minutes=DURACIONES[esp])` tras validar la especialidad y comprobaría la concordancia entre catálogo y reserva para cada entrada.

10. **Líneas 121–133 y 163–174 · Gestión de recursos y duplicación · Media.** Si falla `send_message`, la ejecución no llega a `quit()`. Extraería un único método de envío con `with smtplib.SMTP(host, puerto, timeout=10) as smtp`. Mantendría los asuntos y textos diferenciados y comprobaría el destinatario y el cuerpo completo de cada aviso.

11. **Líneas 112–133 y 159–174 · Consistencia entre persistencia y avisos · Alta.** Cuando empieza el envío, el bloque transaccional ya ha terminado. Si la pasarela falla, la cita puede estar guardada o cancelada aunque el cliente reciba un error. Acordaría qué debe ver el cliente en ese caso. Si la entrega eventual del aviso es un requisito, consideraría registrar un envío pendiente en la misma transacción y procesarlo con reintentos e identificación de duplicados. Evaluaría el coste operativo antes de añadir ese componente.

## Pruebas, rendimiento y estilo

12. **Líneas 149–161 · Pruebas de valores límite · Media.** El ejemplo de reserva no cubre la cancelación. Con un reloj controlado comprobaría 24 h y 1 min, exactamente 24 h y 23 h y 59 min. La comparación estricta de la línea 155 permite los dos primeros casos. Comprobaría también el estado persistido y el número de avisos nuevos. Un rechazo debe conservar la cita activa y no enviar el SMS de cancelación.

13. **Líneas 178–200 · Consultas N+1 · Baja.** El historial ejecuta una consulta inicial y otra por cada cita para recuperar el nombre. Con diez citas se ejecutarían once consultas en ese bloque. Mediría el tiempo y el número de consultas con historiales representativos antes de optimizar. Si el coste lo justifica, emplearía un `JOIN` con `profesionales` y conservaría el orden y los campos de salida.

14. **Líneas 76–79 · Estilo de excepciones, B904 · Baja.** Al traducir el error de análisis de fecha, la relación con la excepción inicial queda implícita. Capturaría `except ValueError as exc` y encadenaría el nuevo error con `from exc`. La respuesta al cliente debe seguir ofreciendo únicamente el mensaje previsto para una fecha inválida.

15. **Líneas 84–87, 127–130, 155 y 168–170 · Legibilidad · Baja.** Daría nombres a la apertura, el último inicio, el paso de 15 minutos y la antelación mínima. Para los avisos, preferiría cadenas formateadas con los formatos de fecha y hora visibles junto a cada valor. Mantendría una prueba del texto exacto, incluidos espacios, acentos y referencia, antes de cambiar la composición del mensaje.
