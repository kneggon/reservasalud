# Bitácora del Lab 2 · ReservaSalud

**Autoría.** ChatGPT (Codex) redactó las interpretaciones y las tablas de esta bitácora a partir de las mediciones del proyecto. Se declaran D2 y D7 en [el registro de IA](lab2-ia.md). La cronología y los resultados se pueden comprobar en el [índice](evidencias/lab2/INDICE.md). Se mantienen las diferencias respecto al procedimiento del enunciado.

## Sesión 1 (Partes 0 a C)

**Registro de mediciones** · [Índice y capturas originales](evidencias/lab2/INDICE.md)

| Fuente | Resultado |
|---|---|
| [E1](evidencias/lab2/E1_20261225T185025Z.txt), [E2](evidencias/lab2/E2_20261225T191557Z.txt) y [E2b](evidencias/lab2/E2b_20261225T191601Z.txt) | Entorno registrado, envío directo a main rechazado y regla activa |
| [E3](evidencias/lab2/E3_20261228T164538Z.txt) | Reserva de prueba, historial y un aviso en Mailpit |
| [E4](evidencias/lab2/E4_20261228T164540Z.txt) | 431 líneas de código, 36 minutos de deuda, ratio del 0,3 %, 7 vulnerabilidades y 0 puntos críticos de seguridad |
| [E5](evidencias/lab2/E5_20261228T164541Z.txt) | 10 cambios del servicio y 3 de main.py. Complejidad ciclomática de 13 en reservar, 5 en cancelar, 3 en crear_tablas y 2 en historial |

En el ensayo de la API se registraron tres reservas ficticias con un aviso por reserva. Los casos de especialidad desconocida, fin de semana y minuto fuera del intervalo devolvieron HTTP 422. El historial y el buzón del teléfono de esas tres pruebas negativas quedaron vacíos.

### Entorno y autoría

E1 recoge Python 3.12.3, Git 2.43.0, Docker 29.10.2, Compose 5.8.1 y GNU Make 4.3. El proyecto invoca `docker compose` como complemento del cliente. El antiguo ejecutable independiente `docker-compose` no coincide con los comandos del Makefile. En el inventario inicial no aparecía `oralab-26ai`. Este laboratorio usa PostgreSQL.

La guía permite reutilizar código de una herramienta si se declara, se entiende y se prueba. Delegar las confirmaciones de Git queda sujeto a D2, el mayor descuento entre el 35 % y tres puntos sobre diez. La redacción asistida de respuestas individuales está declarada bajo D7. En este proyecto la herramienta también confirmó cambios en GitHub.

### B · Reglas del servicio anterior

| Operación y condición | HTTP | Mensaje o efecto |
|---|---:|---|
| Reserva sin especialidad reconocida | 422 | Especialidad desconocida |
| Falta el nombre o el teléfono | 422 | Faltan datos del paciente |
| Teléfono normalizado demasiado corto o con caracteres no numéricos | 422 | Teléfono no válido |
| No se interpreta el inicio en formato ISO | 422 | Fecha no válida |
| La hora de inicio ya pasó | 422 | No se puede reservar en el pasado |
| El día es sábado o domingo | 422 | La consulta no abre en fin de semana |
| Minuto fuera de la cuadrícula o segundos distintos de cero | 422 | Las citas empiezan cada 15 minutos |
| Inicio antes de las 08:00 o posterior a las 19:30 | 422 | Fuera del horario de consulta |
| No hay profesional de la especialidad libre a esa hora de inicio | 409 | No hay profesionales libres |
| Reserva aceptada | 201 | Primer profesional disponible por orden, cita activa y aviso. Cardiología dura 45 minutos y las otras especialidades del catálogo, 30 |
| Cancelación de un identificador inexistente | 404 | La cita no existe |
| La cita ya no está activa | 409 | La cita ya estaba cancelada |
| La cita ya comenzó | 409 | La cita ya ha pasado |
| Antelación inferior a 24 horas | 409 | Solo se puede cancelar con 24 horas de antelación |
| Cancelación válida | 204 | Cita cancelada, hueco disponible y un aviso de cancelación |

La tabla combina la lectura de [la versión de partida](https://github.com/kneggon/reservasalud/blob/245e606/src/citas_api/servicio_citas.py) con las pruebas. Las tres solicitudes manuales rechazadas son las recogidas en B.3. En el caso de Cardiología, el [issue #5](https://github.com/kneggon/reservasalud/issues/5) registra que dos inicios distintos pueden compartir minutos del mismo profesional.

```mermaid
flowchart LR
  Cliente --> API[FastAPI]
  API --> SC[ServicioCitas]
  SC --> BD[(PostgreSQL)]
  SC --> SMS[SMTP y Mailpit]
  SC --> Hora[Reloj del sistema]
  linkStyle 2,3,4 stroke:#c82834,stroke-width:3px
```

Las tres dependencias marcadas condicionan la prueba de reserva. La base de datos determina los huecos, el servidor de correo recoge el aviso y el reloj cambia la validez de la solicitud. Sustituir solo la base de datos todavía deja dos causas de variación.

### C · Riesgo de cambio y coste estimado

| Archivo | Cambios | Complejidad máxima observada en E5 |
|---|---:|---:|
| `servicio_citas.py` | 10 | 13 |
| `main.py` | 3 | No se observa una función por encima del umbral de medición |
| `requirements.txt` y `requirements.in` | 2 cada uno | No aplica |

El servicio acumula 7 cambios más que `main.py`, unas 3,33 veces su frecuencia. Una persona concentra 8 de 10 cambios, el 80 %. El reparto respalda un riesgo de dependencia de una persona, aunque el historial no prueba por sí solo quién podría mantener el servicio. Cuatro de los quince mensajes de partida tienen el formato convencional, el 26,7 % (`245e606`, `17f99b0`, `159bcb1` y `647748c`).

En `cancelar`, el camino inicial más las cuatro decisiones sobre existencia, estado, inicio y antelación dan V(G) = 1 + 4 = 5. Ruff midió 13 en `reservar`. Un límite propuesto de 10 en funciones nuevas exige separar las decisiones que excedían ese valor. La medición local posterior sitúa el máximo en 6.

Para estimar qué parte del coste de desarrollo representa la deuda, el coste inicial es 431 líneas × 30 min/línea = 12 930 min. El cociente 36 / 12 930 = 0,002784 corresponde al 0,2784 %, que redondeado coincide con el 0,3 % de E4 y la calificación A. Con deuda cero daría 0 % y con 12 930 minutos, 100 %. Ese indicador no recoge la concentración de conocimiento ni el acoplamiento con sistemas externos.

E4 informa de siete vulnerabilidades agregadas y cero puntos críticos. No aporta una correspondencia individual entre cada hallazgo y una línea de código. La consulta de historial se trató como prioridad alta por la confidencialidad de las citas, con objetivo de corrección de siete días en el plan. El [PR #12](https://github.com/kneggon/reservasalud/pull/12) conserva la separación entre sentencia y valores.

## Sesión 2 (Partes D a F)

**Registros técnicos** · [Caracterización revisada por Alfonso](https://github.com/kneggon/reservasalud/pull/8#pullrequestreview-6530997698) y [corrección del historial](https://github.com/kneggon/reservasalud/pull/12). La ejecución [E6](evidencias/lab2/E6_20261228T193754Z.txt) contiene 32 pruebas superadas, incluidas las 31 iniciales y la prueba de enlace de parámetros. Esta última usa una conexión simulada.

[E8](evidencias/lab2/E8_revision-ia.md) corresponde al informe de la herramienta sobre la versión inicial. La revisión estructural y su auditoría personal son independientes de dicho informe.

### D · Documentación de decisiones

[Plan de ACS v0.1](quality/PLAN-ACS.md) y [ADR-0001](adr/0001-arquitectura-hexagonal.md) se proponen en el [PR #21](https://github.com/kneggon/reservasalud/pull/21). La revisión de terceros se comprueba en el propio PR.

### E · Clases y valores límite

| Clase o límite | Casos cubiertos | Resultado |
|---|---|---|
| Antes de abrir y apertura | 07:45, 08:00 y 08:15 | 422, 201 y 201 |
| Intervalo de 15 minutos | 12:00 y 12:01 | 201 y 422 |
| Último inicio | 19:15, 19:30 y 19:45 | 201, 201 y 422 |
| Fin de semana | Sábado y domingo | 422 en ambos |
| Cancelación con reloj fijo | 23 h 59 min, 24 h y 24 h 01 min | Rechazo, aceptación y aceptación |

[Horario](../tests/caracterizacion/test_horario.py) y [cancelación](../tests/unit/test_casos_de_uso.py). Una cita de Cardiología que empieza a las 19:30 termina a las 20:15. El servicio acepta el inicio porque comprueba el inicio de la consulta. Con el reloj real, el intervalo de 24 horas calculado al preparar la solicitud se reduce durante su procesamiento. El reloj fijo conserva el valor exacto al validar.

**Variante de E7.** Se ejecutó [la misma prueba de #12](../tests/caracterizacion/test_parametros_historial.py) con una conexión simulada y dos valores normales. En [E7a](evidencias/lab2/E7a_20261228T204527Z.txt) se añadió solo el archivo de prueba a la copia temporal de `74e0aac`. La conexión recibió un argumento en lugar de dos y la prueba falló. En [E7b](evidencias/lab2/E7b_20261228T204538Z.txt) pasó en `4c05a25`. [Ejecución](https://github.com/kneggon/reservasalud/actions/runs/52382009344). Es una comprobación de la interfaz de persistencia. No reproduce la inyección solicitada en E.5 ni prueba su efecto contra PostgreSQL.

### F · Contraste del informe

El [informe de contraste](revision-estructural.md) se incorporó en [#20](https://github.com/kneggon/reservasalud/pull/20). E8 sí identifica el problema del historial. Las pruebas permiten distinguir el comportamiento actual de las propuestas de modificación, por ejemplo, en el horario y los solapamientos. Sin ellas habría que reconstruir las reservas, revisar el historial y contar los avisos después de cada cambio. No se midió el tiempo de una revisión manual independiente. Las dos lecturas proceden de IA, por lo que no se atribuye al estudiante una comparación personal anterior a E8.

### F.4 · Comentarios en el repositorio del compañero

- [Caracterización #9 · Segundo SMS al repetir una cancelación](https://github.com/asuarez68/reservasalud/pull/9#issuecomment-7989991517)
- [Plan #20 · Umbrales, responsables y evidencias de G4 a G6](https://github.com/asuarez68/reservasalud/pull/20#issuecomment-7989902168)
- [Plan #20 · Pregunta sobre disponibilidad y el error 409](https://github.com/asuarez68/reservasalud/pull/20#pullrequestreview-6477901854)
- [Respuesta sobre el error 409 y la medición mensual](https://github.com/asuarez68/reservasalud/pull/20#issuecomment-8070357293)
- [Revisión del cierre del plan y el recuento de pruebas](https://github.com/asuarez68/reservasalud/pull/24#pullrequestreview-6509278043)

## Sesión 3 (Partes G y H)

**Mediciones en GitHub Actions** · [Ubuntu 24.04, Python 3.12](https://github.com/kneggon/reservasalud/actions/runs/52370320994)

[E9](evidencias/lab2/E9_20261228T193755Z.txt) registra los seis commits de la migración y 32 pruebas superadas tras retirar el servicio heredado.

| Suite | Casos | Media de cinco pasadas | Media por caso |
|---|---:|---:|---:|
| Caracterización | 32 | 2,783 s | 87,0 ms |
| Unitarias | 37 | 0,130 s | 3,5 ms |

Los tiempos de [E10a](evidencias/lab2/E10a_20261228T193746Z.txt) proceden de los casos de prueba de los informes JUnit. En [E10b](evidencias/lab2/E10b_20261228T193740Z.txt) la lista de contenedores estaba vacía y pasaron las 37 unitarias. La comprobación de arquitectura detectó dos contratos rotos en [E11a](evidencias/lab2/E11a_20261228T193740Z.txt). Tras restaurar el archivo, se cumplieron los tres contratos en [E11b](evidencias/lab2/E11b_20261228T193740Z.txt).

### G · Comparación para 400 pruebas

El repositorio sustituye el acceso directo a PostgreSQL, el notificador separa SMTP y el reloj controla el instante de evaluación. Ahora la prueba de cancelación puede repetir exactamente los casos de ambos lados del umbral de 24 horas. Las 37 pruebas unitarias superadas sin servicios satisfacen el RC-3 propuesto.

Con N = 400, una fracción unitaria f, tiempo unitario tu = 3,5 ms y tiempo de caracterización tc = 87,0 ms, la estimación secuencial es T(f) = N × [f × tu + (1 − f) × tc]. Son medias redondeadas, sin sumar arranque ni paralelismo.

| Fracción unitaria | Cálculo | Tiempo estimado | T(0) / T(f) |
|---|---|---:|---:|
| 0 % | 400 × 87,0 ms | 34,80 s | 1,00 |
| 90 % | 360 × 3,5 ms + 40 × 87,0 ms | 4,74 s | 7,34 |
| 100 % | 400 × 3,5 ms | 1,40 s | 24,86 |

El cociente 7,34 está entre 1 y 24,86. La estimación justifica llevar las combinaciones de reglas a pruebas unitarias y conservar pruebas integradas para detectar fallos de SQL, correo y HTTP.

### H · Dependencias transitivas

Los casos de uso importan los modelos. Si los modelos pasan a importar una biblioteca de infraestructura, los casos de uso también dependen de ella de forma indirecta. E11a detectó tanto el camino directo como el transitivo. Volver a los modelos originales eliminó ambos caminos en E11b. [Contratos del PR #15](https://github.com/kneggon/reservasalud/pull/15) y [ADR-0002](adr/0002-arquitectura-como-prueba.md).

## Sesión 4 (Partes I y J)

**Resultados de los controles** · [PR #16](https://github.com/kneggon/reservasalud/pull/16)

| Registro | Resultado |
|---|---|
| [E12a](evidencias/lab2/E12a_20261228T194435Z.txt) y [E12b](evidencias/lab2/E12b_20261228T194435Z.txt) | Gitleaks rechazó un valor sintético e import-linter rechazó un import prohibido. Ningún intento cambió el historial. |
| [E13a](evidencias/lab2/E13a_20261228T194352Z.txt) | Trivy notificó cuatro alertas altas asociadas a python-multipart 0.0.17. El análisis de Sonar tampoco pasó en la primera ejecución. |
| [E13b](evidencias/lab2/E13b_20261228T195406Z.txt) | Tras retirar la dependencia y configurar Sonar en GitHub Actions, los cuatro controles pasaron en la revisión 84a4c33. |
| [E14a](evidencias/lab2/E14a_20261228T194905Z.txt) | La regla local de Semgrep marcó una muestra estática con un entero constante. El [PR #18](https://github.com/kneggon/reservasalud/pull/18) se cerró sin fusionar. Esta variante evitó cambiar el historial de pacientes. |

Las capturas de E6 y E9 a E14a se generaron sobre las ramas de trabajo en ejecutores de GitHub Actions con el script del laboratorio. El índice enlaza los PR y las ejecuciones. Las tablas y referencias las ha recopilado ChatGPT (Codex). En este documento las interpretaciones posteriores están identificadas como texto de la herramienta.

### I · Dependencias y revisión

Trivy decide sobre las versiones concretas de cada ejecución. Dependabot vigila las versiones declaradas y puede proponer actualizaciones cuando se publica información nueva. Una ejecución correcta hoy conserva su resultado histórico. Ante una nueva alerta se debe repetir el análisis, comprobar el alcance y revisar la actualización. Si la dependencia dejó de usarse, eliminarla evita conservar una superficie de mantenimiento innecesaria.

En [#16](https://github.com/kneggon/reservasalud/pull/16) se retiró la dependencia de formularios en la rama de trabajo y se comprobó el resultado con los cuatro controles. La API utiliza JSON. [ADR-0003](adr/0003-eliminar-python-multipart.md) explica la alternativa de actualizar frente a retirar el paquete. No consta una fusión de Dependabot en las evidencias de esta decisión.

### J · Comprobaciones de entrega

El [plan, apartados 7 y 12](quality/PLAN-ACS.md) distingue la línea base de las mediciones posteriores. Los 69 casos corresponden a 32 de caracterización y 37 unitarios. E13b acredita el estado de cuatro trabajos de CI, no la aprobación de un propietario. El ensayo posterior de G3 consta en E14b y E14c. El paquete se genera desde la rama principal y se verifica su suma antes de adjuntarlo a la versión. El índice separa los resultados de las pruebas de la publicación de la versión.

### Comprobación de G3 posterior a la publicación · 28/12/2026

El [PR #26](https://github.com/kneggon/reservasalud/pull/26) añadía una anotación temporal. Con [los cuatro trabajos en verde](https://github.com/kneggon/reservasalud/actions/runs/52388765492), la revisión de propietario seguía pendiente. [E14b](evidencias/lab2/E14b_20261228T212642Z.txt) recoge el rechazo por la política de main. [E14c](evidencias/lab2/E14c_20261228T212643Z.txt) confirma que el PR estaba bloqueado y requería revisión. El ensayo se cerró sin fusionarse y se eliminó la rama.

La [versión 1.0.0](https://github.com/kneggon/reservasalud/releases/tag/v1.0.0) conserva su paquete original. E15 documenta su publicación. E14b y E14c se capturaron más tarde, por lo que constan como complemento en el [índice](evidencias/lab2/INDICE.md). Esta comprobación no acredita revisiones anteriores.
