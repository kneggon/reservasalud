# ADR-0003 · Retirar python-multipart mientras la API solo reciba JSON

- **Estado** · Propuesta pendiente de aprobación. La retirada está en [#16](https://github.com/kneggon/reservasalud/pull/16), revisión `84a4c33`. En el corte de [main de referencia](https://github.com/kneggon/reservasalud/commit/333ea7135104c4fa3faccc195fc04c6912b1d7dd) el paquete seguía fijado.
- **Fecha** · 28 de diciembre de 2026.
- **Decisores propuestos** · Responsable del servicio, revisor de código y responsable técnico.
- **Autoría** · Propuesta redactada por ChatGPT (Codex). Texto generado por IA, supuesto D7 del laboratorio.

## Contexto

El [listado original](https://github.com/kneggon/reservasalud/blob/333ea7135104c4fa3faccc195fc04c6912b1d7dd/requirements.in) fijaba `python-multipart==0.0.17` para una futura subida de justificantes médicos. Esa función quedó aplazada. El [archivo de versiones](https://github.com/kneggon/reservasalud/blob/333ea7135104c4fa3faccc195fc04c6912b1d7dd/requirements.txt) lo atribuía directamente a `requirements.in`.

La búsqueda en `src/` no encontró referencias a `multipart`, `Form(` ni `UploadFile`. La [API](../../src/citas_api/api/app.py) recibe los datos de reserva en el modelo `SolicitudCita` y utiliza parámetros de ruta o consulta para el resto de operaciones. La resolución de dependencias del PR ya no incluye el paquete y la construcción pasó en un entorno limpio.

En [E13a](../evidencias/lab2/E13a_20261228T194352Z.txt), Trivy registró cuatro hallazgos de severidad alta y ninguno crítico. Los cuatro correspondían a esa versión. La decisión debe resolver el bloqueo sin alterar el contrato de la API.

## Opciones consideradas

| Alternativa | Ventaja | Coste o límite |
|---|---|---|
| Actualizar a una versión corregida | Conserva la capacidad de recibir formularios. Es la alternativa que se valoraría ante una propuesta de actualización de Dependabot. | Mantiene una dependencia sin consumidor actual y obliga a comprobar que la versión elegida resuelve los cuatro avisos. |
| Eliminar la dependencia directa y regenerar las versiones fijadas | Retira del entorno una funcionalidad aplazada y evita mantener el paquete. | La futura subida de archivos requerirá revisar de nuevo sus dependencias y añadir pruebas específicas. |
| Aceptar temporalmente el riesgo | Evita cambios inmediatos de instalación. | Los avisos y el bloqueo de G1 continuarían. Exigiría una excepción motivada, responsable y caducidad. |

## Decisión

Se propone integrar la retirada en los dos archivos de dependencias del [PR #16](https://github.com/kneggon/reservasalud/pull/16/files). Eliminar solo la línea de entrada dejaría instalada la versión anterior en los entornos que leen el archivo fijado. El criterio para conservar una dependencia es que una ruta activa o un requisito transitivo la necesite. No consta una propuesta concreta de Dependabot en las evidencias disponibles.

## Consecuencias

El [análisis posterior a la retirada](https://github.com/kneggon/reservasalud/actions/runs/52371525476) superó Trivy, Semgrep, construcción y pruebas. El fallo de Sonar de esa ejecución se trató por separado. [E13b](../evidencias/lab2/E13b_20261228T195406Z.txt) registra los cuatro controles superados en la revisión final analizada del PR. La aprobación del revisor sigue siendo un requisito distinto.

Los umbrales propuestos son cero apariciones del paquete en las dependencias resueltas mientras no haya formularios, cero hallazgos altos o críticos corregibles en G1 y ningún fallo funcional tras instalar desde cero. Si el paquete reaparece, se identificará qué dependencia lo exige. Si vuelve el requisito de adjuntos, se evaluará una versión compatible y corregida, se probará el nuevo contrato y se actualizará esta decisión antes de incorporar la función.
