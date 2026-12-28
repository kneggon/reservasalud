# ADR-0002 · Comprobar la dirección de las dependencias con import-linter

- **Estado** · Propuesta documental. [#15](https://github.com/kneggon/reservasalud/pull/15) integró los contratos. La aprobación de esta ADR está pendiente.
- **Fecha** · 28 de diciembre de 2026.
- **Decisores propuestos** · Responsable de arquitectura, revisor de código y responsable técnico.
- **Autoría** · Propuesta redactada por ChatGPT (Codex). Texto generado por IA, supuesto D7 del laboratorio.

## Contexto

La separación de [ADR-0001](0001-arquitectura-hexagonal.md) puede degradarse sin que falle una reserva. Una importación de infraestructura en un modelo también afecta a los casos de uso que lo importan. Para detectar ese camino hace falta comprobar dependencias transitivas.

La prueba controlada de [E11a](../evidencias/lab2/E11a_20261228T193740Z.txt) añadió temporalmente dos importaciones en `dominio.modelos`. El orden de capas internas seguía siendo válido, pero fallaron dos contratos. El dominio accedía directamente a `smtplib` y `sqlalchemy`. La aplicación llegaba a ambos a través del modelo. Tras restaurar el archivo, [E11b](../evidencias/lab2/E11b_20261228T193740Z.txt) registró tres contratos cumplidos y cero rotos.

## Opciones consideradas

| Alternativa | Ventaja | Coste o límite |
|---|---|---|
| Contratos declarativos con import-linter | Comprueba caminos directos e indirectos y muestra la cadena que infringe la regla. | Exige mantener la configuración cuando cambian los paquetes. |
| Revisión manual | El revisor puede valorar el contexto y la intención. | Una dependencia indirecta puede quedar fuera de los archivos visibles en el PR. |
| Prueba propia con `ast` | Permite personalizar las restricciones por módulo. | Hay que resolver importaciones relativas, formar el grafo y mantener el recorrido transitivo. |

## Decisión

Se propone conservar los tres contratos de [pyproject.toml](../../pyproject.toml) y activar la inspección de paquetes externos con `include_external_packages = true`. El contrato de capas permite dependencias hacia abajo en el orden API, adaptadores, aplicación y dominio. Los otros dos contratos excluyen del dominio y de los casos de uso las bibliotecas de infraestructura enumeradas para cada paquete.

En la revisión `84a4c33` del [PR #16](https://github.com/kneggon/reservasalud/pull/16), el control local ejecuta `lint-imports` antes de que Ruff pueda retirar una importación sin uso. [E12b](../evidencias/lab2/E12b_20261228T194435Z.txt) documenta el rechazo de un intento de commit. El flujo de CI vuelve a comprobar la estructura en G1. [E13b](../evidencias/lab2/E13b_20261228T195406Z.txt) acredita el resultado de esa rama, sin presuponer la aprobación del PR.

## Consecuencias

Los fallos señalan el recorrido exacto que debe revisarse. A cambio, el equipo debe adaptar los contratos al mover paquetes y mantener la revisión manual para dependencias dinámicas o bibliotecas que aún no estén enumeradas. Una excepción amplia en `ignore_imports` podría ocultar una regresión.

El criterio de integración propuesto exige tres contratos cumplidos, cero rotos y cero excepciones sin justificar. Ante una infracción se revisará la primera dependencia indebida y se trasladará al adaptador correspondiente. Una excepción requerirá una ADR con motivo, alcance, responsable y fecha de revisión. Después de cambiar un contrato se repetirá la prueba negativa y se comprobará que el código restaurado vuelve a pasar.
