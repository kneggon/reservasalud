# ADR-0001 · Separar las reglas de citas mediante puertos y adaptadores

- **Estado** · Propuesta documental. El cambio técnico se integró en [#13](https://github.com/kneggon/reservasalud/pull/13). La aprobación de esta ADR está pendiente.
- **Fecha** · 28 de diciembre de 2026.
- **Decisores propuestos** · Responsable de desarrollo, revisor de código y responsable técnico.
- **Autoría** · Propuesta redactada por ChatGPT (Codex). Texto generado por IA, supuesto D7 del laboratorio.

## Contexto

Reservar una cita exigía coordinar reglas de agenda, consultas a PostgreSQL y avisos. Probar qué ocurre justo al alcanzar el límite de cancelación dependía además de la hora de ejecución. La concentración de cambios hacía especialmente costoso modificar este servicio.

En [E5](../evidencias/lab2/E5_20261228T164541Z.txt), `servicio_citas.py` acumuló 10 cambios frente a 3 en `main.py`. Una persona realizó 8 de los 10 cambios (80 %). Esa concentración señala riesgo de dependencia de una sola persona, aunque el historial por sí solo no permite determinar el *bus factor*. Ruff midió una complejidad ciclomática de 13 en `reservar` y de 5 en `cancelar`. La deuda global de 36 minutos sobre 431 líneas de [E4](../evidencias/lab2/E4_20261228T164540Z.txt) no refleja por sí sola el coste de probar esas reglas.

## Opciones consideradas

| Alternativa | Beneficio | Coste o límite |
|---|---|---|
| Puertos y adaptadores | Permite fijar la hora, observar los avisos y cambiar el almacenamiento durante una prueba. | Obliga a mantener interfaces y dobles coherentes con producción. |
| Capas clásicas sin inversión de dependencias | Agrupa el código por responsabilidad con pocos cambios iniciales. | Si la aplicación importa el repositorio concreto, las pruebas de reglas siguen dependiendo de la infraestructura o de sustituciones de módulos. |
| Conservar el servicio y probar solo de extremo a extremo | Evita la migración y comprueba la integración real. | Cada caso de frontera requiere preparar datos, servicios y tiempo. Es más difícil aislar la causa de un fallo. |

## Decisión

Se propone mantener las reglas en el dominio y coordinar las operaciones desde [los casos de uso](../../src/citas_api/aplicacion/citas.py). Los [puertos](../../src/citas_api/dominio/puertos.py) expresan los contratos de repositorio, notificación y reloj. La [fábrica HTTP](../../src/citas_api/api/app.py) conecta los adaptadores de producción. La consulta del historial necesita únicamente el repositorio. La reserva y la cancelación reciben además el reloj y el notificador.

La migración conserva el comportamiento observado. [E6](../evidencias/lab2/E6_20261228T193754Z.txt) y [E9](../evidencias/lab2/E9_20261228T193755Z.txt) registran 32 casos superados antes y después de retirar el servicio. El [solapamiento de citas](https://github.com/kneggon/reservasalud/issues/5) requiere una decisión funcional propia.

## Consecuencias

En cinco pasadas, [E10a](../evidencias/lab2/E10a_20261228T193746Z.txt) midió 3,5 ms por caso unitario y 87,0 ms por caso de caracterización. Son suites distintas y la comparación describe ese entorno. [E10b](../evidencias/lab2/E10b_20261228T193740Z.txt) confirma que las 37 unitarias se ejecutan sin contenedores activos.

La separación añade módulos y exige comprobar que los dobles siguen reproduciendo el contrato real. Si una sola prueba unitaria requiere PostgreSQL o SMTP, se revisará la dependencia introducida. Si falla cualquier caso de caracterización sin un cambio funcional acordado, se detendrá la integración y se localizará el primer paso que cambió el resultado. La revisión cruzada de los puertos debe repartir el conocimiento del componente.
