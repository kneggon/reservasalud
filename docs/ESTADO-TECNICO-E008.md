# ReservaSalud · Laboratorio 2 · E008

## Evidencias registradas a 28 de diciembre de 2026

Este corte corresponde a `main` tras integrar el [PR #8](https://github.com/kneggon/reservasalud/pull/8) en [7949c28](https://github.com/kneggon/reservasalud/commit/7949c28916f9e6b9a0f970f3c2695d0896d463c8). Los identificadores de la tabla indican la revisión medida. En cada PR se pueden consultar los archivos originales en «Files changed».

| Evidencia | Resultado observado | Revisión | Capturas |
|---|---|---|---|
| E1 | Versiones del entorno de trabajo | `46d5d6c` | [PR #9](https://github.com/kneggon/reservasalud/pull/9/files) |
| E2 y E2b | Rechazo del envío directo a `main` y regla activa | `dec722c` y `46d5d6c` | [PR #9](https://github.com/kneggon/reservasalud/pull/9/files) |
| E3 | Reserva, consulta del historial y aviso en Mailpit | `78191d1` | [PR #10](https://github.com/kneggon/reservasalud/pull/10/files) |
| E4 | SonarQube Cloud registró 431 líneas de código, 36 minutos de deuda y un 0,3 % de deuda técnica | `78191d1` | [PR #10](https://github.com/kneggon/reservasalud/pull/10/files) |
| E5 | Ruff midió una complejidad de 13 en `reservar` y 5 en `cancelar`. El umbral 1 produjo cuatro avisos C901 y el código de salida 1 | `78191d1` | [PR #10](https://github.com/kneggon/reservasalud/pull/10/files) |

El [PR #9](https://github.com/kneggon/reservasalud/pull/9) se integró antes de las mediciones E3 a E5. El [PR #10](https://github.com/kneggon/reservasalud/pull/10) estaba abierto al registrar este corte. La caracterización del [issue #4](https://github.com/kneggon/reservasalud/issues/4) cuenta con [revisión de Alonso](https://github.com/kneggon/reservasalud/pull/8#pullrequestreview-6530997698). El [plan de ACS](https://github.com/kneggon/reservasalud/issues/3) y el [solapamiento en Cardiología](https://github.com/kneggon/reservasalud/issues/5) tienen seguimiento independiente.

## F.4 · Revisión del repositorio de Alonso

- [Cancelación repetida y segundo aviso](https://github.com/asuarez68/reservasalud/pull/9#issuecomment-7989991517).
- [Umbrales, responsables y evidencias de G4 a G6](https://github.com/asuarez68/reservasalud/pull/20#issuecomment-7989902168).
- [Disponibilidad y HTTP 409](https://github.com/asuarez68/reservasalud/pull/20#pullrequestreview-6477901854) y [seguimiento de la medición mensual](https://github.com/asuarez68/reservasalud/pull/20#issuecomment-8070357293).
- [Cierre del plan y recuento de pruebas](https://github.com/asuarez68/reservasalud/pull/24#pullrequestreview-6509278043).

## Ensayo local previo a G–J

El 27 de diciembre, a las 13:42:30 UTC, se ejecutó una comparación en Docker con Python 3.12, PostgreSQL 17.12 y Mailpit 1.34.0. El registro privado `resultado-20261227T134230Z.txt` recoge estos resultados.

| Prueba | Resultado | Alcance |
|---|---|---|
| Caracterización inicial | 31 de 31 en 2,30 s | Código del PR #8 en `0b021a8` |
| Unitarias sin servicios | 37 de 37 en 0,51 s | Copia refactorizada |
| Arquitectura y estilo | 3 contratos cumplidos y 29 archivos con formato correcto | Import Linter y Ruff sobre la copia refactorizada |
| Ejecución conjunta | 69 de 69 en 3,93 s | 31 de caracterización, 37 unitarias y una prueba privada de reinicio |

La prueba privada de reinicio queda fuera del recuento de 68 casos del proyecto. Las cifras del ensayo solo describen esas copias locales. Para cerrar la entrega quedan por acreditar E6 a E15 y sus variantes, las revisiones requeridas, los controles de GitHub Actions y SonarQube Cloud, y la publicación de la versión con su paquete de evidencias.

Índice técnico elaborado por ChatGPT (Codex) a partir de las capturas, los enlaces y los registros de ejecución disponibles.
