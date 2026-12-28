# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)

**Registro de mediciones** · [Índice y capturas originales](evidencias/lab2/INDICE.md)

| Fuente | Resultado |
|---|---|
| [E1](evidencias/lab2/E1_20261225T185025Z.txt), [E2](evidencias/lab2/E2_20261225T191557Z.txt) y [E2b](evidencias/lab2/E2b_20261225T191601Z.txt) | Entorno registrado, envío directo a main rechazado y regla activa |
| [E3](evidencias/lab2/E3_20261228T164538Z.txt) | Reserva de prueba, historial y un aviso en Mailpit |
| [E4](evidencias/lab2/E4_20261228T164540Z.txt) | 431 líneas de código, 36 minutos de deuda, ratio del 0,3 %, 7 vulnerabilidades y 0 puntos críticos de seguridad |
| [E5](evidencias/lab2/E5_20261228T164541Z.txt) | 10 cambios del servicio y 3 de main.py. Complejidad ciclomática de 13 en reservar, 5 en cancelar, 3 en crear_tablas y 2 en historial |

En el ensayo de la API se registraron tres reservas ficticias con un aviso por reserva. Los casos de especialidad desconocida, fin de semana y minuto fuera del intervalo devolvieron HTTP 422. El historial y el buzón del teléfono de esas tres pruebas negativas quedaron vacíos.

## Sesión 2 (Partes D a F)

**Registros técnicos** · [Caracterización revisada por Alonso](https://github.com/kneggon/reservasalud/pull/8#pullrequestreview-6530997698) y [corrección del historial](https://github.com/kneggon/reservasalud/pull/12). La ejecución [E6](evidencias/lab2/E6_20261228T193754Z.txt) contiene 32 pruebas superadas, incluidas las 31 iniciales y la prueba de enlace de parámetros. Esta última usa una conexión simulada. E7a y E7b siguen sin acreditar.

[E8](evidencias/lab2/E8_revision-ia.md) corresponde al informe de la herramienta sobre la versión inicial. La revisión estructural y su auditoría personal son independientes de dicho informe.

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

## Sesión 4 (Partes I y J)

**Resultados de los controles** · [PR #16](https://github.com/kneggon/reservasalud/pull/16)

| Registro | Resultado |
|---|---|
| [E12a](evidencias/lab2/E12a_20261228T194435Z.txt) y [E12b](evidencias/lab2/E12b_20261228T194435Z.txt) | Gitleaks rechazó un valor sintético e import-linter rechazó un import prohibido. Ningún intento cambió el historial. |
| [E13a](evidencias/lab2/E13a_20261228T194352Z.txt) | Trivy notificó cuatro alertas altas asociadas a python-multipart 0.0.17. El análisis de Sonar tampoco pasó en la primera ejecución. |
| [E13b](evidencias/lab2/E13b_20261228T195406Z.txt) | Tras retirar la dependencia y configurar Sonar en GitHub Actions, los cuatro controles pasaron en la revisión 84a4c33. |
| [E14a](evidencias/lab2/E14a_20261228T194905Z.txt) | La regla local de Semgrep marcó una muestra estática con un entero constante. El [PR #18](https://github.com/kneggon/reservasalud/pull/18) se cerró sin fusionar. Esta variante evitó cambiar el historial de pacientes. |

Las capturas de E6 y E9 a E14a se generaron sobre las ramas de trabajo en ejecutores de GitHub Actions con el script del laboratorio. El índice enlaza los PR y las ejecuciones. Las tablas y referencias las ha recopilado ChatGPT (Codex). Las respuestas personales de la bitácora quedan pendientes.
