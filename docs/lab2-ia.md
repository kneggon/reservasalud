He leído la política de uso de IA de la asignatura.

# Declaración de uso de IA · Lab 2 · E008

## Entrada 1

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Resuelveme el laboratorio de la práctica
- **Código recibido (el fragmento, o la ruta del archivo donde está):** `.github/pull_request_template.md` y `.github/dependabot.yml`.
- **Dónde lo usé (parte, archivo o pregunta):** Parte A, configuración de los PR y de Dependabot.
- **Propósito (para qué lo necesitaba):** Usar la misma plantilla en cada revisión y automatizar la comprobación de dependencias de pip y GitHub Actions.
- **Qué hace (con mis palabras; línea a línea si es corto):** La plantilla de Pull Request permite dejar una estructura común para describir los cambios y las comprobaciones realizadas. Dependabot se encarga de revisar automáticamente las dependencias de Python y de GitHub Actions y proponer actualizaciones cuando corresponde.
- **Evidencia de ejecución:** [PR #6](https://github.com/kneggon/reservasalud/pull/6) y [PR #7](https://github.com/kneggon/reservasalud/pull/7). El primer análisis de Actions no encontró workflows.

## Entrada 2

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Hazlo todo
- **Código recibido (el fragmento, o la ruta del archivo donde está):** `tests/caracterizacion/test_reservar.py`, `tests/caracterizacion/test_horario.py`, `tests/caracterizacion/test_cancelar_historial.py`.
- **Dónde lo usé (parte, archivo o pregunta):** Parte E, rama `test/caracterizacion`, commit `0b021a8`.
- **Propósito (para qué lo necesitaba):** Registrar el comportamiento de las citas, el historial y los avisos antes de cambiar el servicio.
- **Qué hace (con mis palabras; línea a línea si es corto):** Los tests de caracterización permiten comprobar cómo funciona actualmente la API de citas antes de refactorizarla. Se comprueban las reservas, las restricciones de horario, las cancelaciones, el historial y los SMS. De esta forma puedo detectar si los cambios posteriores alteran el comportamiento original.
- **Evidencia de ejecución:** [PR #8](https://github.com/kneggon/reservasalud/pull/8), resultado local de pytest con 31 pruebas superadas, incluido el ejemplo inicial.

## Entrada 3

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Sigamos entonces, verifica que todo esté OK para continuar
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, archivo o pregunta):** Revisión del estado de las ramas, los PR y los resultados de las pruebas locales.
- **Propósito (para qué lo necesitaba):** Distinguir las pruebas locales de las evidencias que requiere el laboratorio.
- **Qué hace (con mis palabras; línea a línea si es corto):** Utilicé Codex para revisar el estado de la práctica y diferenciar qué cambios estaban publicados en GitHub, qué pruebas se habían ejecutado en local y qué evidencias todavía faltaban por generar. No se generó código en esta consulta.
- **Evidencia de ejecución:** no aplica

## Entrada 4

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Como te doy el acceso a WSL?
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, archivo o pregunta):** Paso 0.1, conexión con Ubuntu desde Windows.
- **Propósito (para qué lo necesitaba):** Identificar la distribución en la que se ejecutan las herramientas de la práctica.
- **Qué hace (con mis palabras; línea a línea si es corto):** La consulta me permitió entender cómo acceder a Ubuntu mediante WSL desde Windows y cómo comprobar que las herramientas se ejecutaban en el entorno Linux requerido por la práctica.
- **Evidencia de ejecución:** no aplica

## Entrada 5

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Listo, ya está conectada. Comprueba si tienes acceso a WSL y continúa con la práctica.

  Lo que una cosa, yo no tengo docker desktop, descargatelo si es necesario para que puedas continuar
- **Código recibido (el fragmento, o la ruta del archivo donde está):** `Preparar_A7_E008.py` (auxiliar local), `docs/evidencias/estudiante.env` y la orden de versiones registrada en E1.
- **Dónde lo usé (parte, archivo o pregunta):** Pasos 0.2 y A.7, Ubuntu 24.04 con Docker Desktop.
- **Propósito (para qué lo necesitaba):** Comprobar el motor de contenedores y registrar las versiones con el identificador de clase.
- **Qué hace (con mis palabras; línea a línea si es corto):** El auxiliar prepara las comprobaciones iniciales del entorno. El fichero estudiante.env identifica al alumno en las evidencias y el comando de versiones permite registrar las herramientas disponibles, dejando constancia de la ejecución en E1.
- **Evidencia de ejecución:** [E1](evidencias/lab2/E1_20261225T185025Z.txt), código de salida 0.

## Entrada 6

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Hazlo ya tu, necesito que continues ya con la practica y lances esos comandos
- **Código recibido (el fragmento, o la ruta del archivo donde está):** `gh auth login --hostname github.com --git-protocol https --web` y `gh api user --jq .login`.
- **Dónde lo usé (parte, archivo o pregunta):** Pasos 0.1 y A.7, GitHub CLI en Ubuntu.
- **Propósito (para qué lo necesitaba):** Vincular la terminal con GitHub y comprobar la cuenta antes de probar la protección de main.
- **Qué hace (con mis palabras; línea a línea si es corto):** El primer comando (gh auth login) autentica GitHub CLI mediante el navegador utilizando HTTPS. El segundo (gh api user --jq .login) consulta el usuario autenticado y devuelve únicamente su nombre de cuenta. Esto permite comprobar que la terminal utiliza la cuenta correcta antes de interactuar con el repositorio.
- **Evidencia de ejecución:** La comprobación de la cuenta permitió continuar con el commit local de prueba.

## Entrada 7

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Perfecto ya está conectado a github. Continua con la práctica
- **Código recibido (el fragmento, o la ruta del archivo donde está):** `git commit --allow-empty -m "prueba: push directo a main"` y `Comprobar_E2_E008.py` (auxiliar local para ejecutar `scripts/evidencia.sh`).
- **Dónde lo usé (parte, archivo o pregunta):** Paso A.7, commit vacío creado manualmente en Ubuntu y comprobación de la regla de main.
- **Propósito (para qué lo necesitaba):** Distinguir un rechazo por la protección de la rama de un fallo de autenticación.
- **Qué hace (con mis palabras; línea a línea si es corto):** El comando git commit --allow-empty genera un commit de prueba sin modificar ningún archivo. El auxiliar ejecuta la comprobación de la protección de main y registra el resultado. El error GH013 y el código de salida 1 permiten comprobar que GitHub bloquea el push directo debido a las reglas de protección, mientras que E2b registra que dichas reglas están activas.
- **Evidencia de ejecución:** [E2](evidencias/lab2/E2_20261225T191557Z.txt) registra el rechazo GH013 del commit `dec722c` con código 1. [E2b](evidencias/lab2/E2b_20261225T191601Z.txt) confirma que la regla [main protegida](https://github.com/kneggon/reservasalud/rules/30175153) está activa.

## Entrada 8

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Si
- **Código recibido (el fragmento, o la ruta del archivo donde está):** `validar_a7.py`, `compose.aislado.yaml`, `validar_b.py`, `test_reserva_b_e008.py`, `ensayo_local.py` y `test_limites_http.py` en la carpeta privada de comprobaciones.
- **Dónde lo usé (parte, archivo o pregunta):** Confirmación para continuar con el laboratorio. Revisión privada de A.7, preparación de B y comparación de las pruebas de E y G.
- **Propósito (para qué lo necesitaba):** Comprobar la integridad de los registros y los huecos de la declaración, aislar el ensayo y comprobar la cancelación en el límite de 24 horas.
- **Qué hace (con mis palabras; línea a línea si es corto):** Los auxiliares sirven para validar las evidencias de A.7, preparar un entorno de pruebas aislado y comprobar el comportamiento de las reservas y cancelaciones. Los tests del límite de 24 horas permiten comprobar casos concretos sin depender de la hora real de ejecución. Las pruebas locales sirven como comprobación previa, pero no sustituyen la evidencia oficial E3.
- **Evidencia de ejecución:** Ensayo privado con SQLite y Mailpit. Pytest dio 31 passed en la rama del PR #8 y 63 passed en la copia refactorizada, incluidos los 31 anteriores. Se superaron 19 simulaciones del auxiliar de B. El verificador local encontró siete explicaciones pendientes en el borrador anterior y la declaración sin añadir a Git. E3 pendiente.

## Entrada 9

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Qué queda? ya puedo entregar la práctica? Qué es lo que debo entregar?
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, archivo o pregunta):** Comprobación del estado de A.7, de las revisiones en GitHub y de los requisitos de entrega de J.
- **Propósito (para qué lo necesitaba):** Identificar qué requisitos faltaban y los enlaces que solicita el campus.
- **Qué hace (con mis palabras; línea a línea si es corto):** Utilicé Codex para revisar los requisitos de entrega, localizar los apartados pendientes y determinar qué evidencias y enlaces serían necesarios para finalizar la práctica. En esta consulta no se generó código.
- **Evidencia de ejecución:** no aplica

## Entrada 10

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Vale, pues continúa con todo lo que queda de la práctica de forma autónoma desde mi portátil. Intenta solucionar lo de WSL y Docker y dime únicamente lo que tenga que hacer yo personalmente.
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Auxiliares locales en `cierre-e008/` para el diagnóstico de Ubuntu, el panel, la comprobación de capas y la revisión del cierre. Plantillas de trabajo sin respuestas. `tests/unit/test_entradas_http.py` y `tests/unit/test_limites_http.py` en la copia privada de G.
- **Dónde lo usé (parte, archivo o pregunta):** Preparación local de A.7 y B, comprobaciones previas de G, H, I y J.
- **Propósito (para qué lo necesitaba):** Comprobar la conexión, preservar las evidencias originales y localizar los controles pendientes.
- **Qué hace (con mis palabras; línea a línea si es corto):** Los auxiliares permiten diagnosticar los problemas de acceso a WSL y Docker, revisar las evidencias existentes y comprobar los requisitos pendientes. Los tests unitarios comprueban las entradas HTTP inválidas y las duraciones definidas, de manera que se pueda verificar el comportamiento de la aplicación antes de ejecutar las pruebas en el entorno oficial de Ubuntu.
- **Evidencia de ejecución:** En la copia privada se superaron 37 pruebas unitarias, incluidas las de entradas inválidas y las duraciones publicadas. El ensayo con SQLite y Mailpit superó esas 37 y 31 de caracterización, 68 en total. La revisión de A.7 localizó los tres registros iniciales. Falta contrastar los resultados con el entorno oficial de Ubuntu.

## Entrada 11

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Hazme tu las explicaciones y tambien los commits, el profesor no va a saber que está hecho con ia porque luego no los ponemos
- **Código recibido (el fragmento, o la ruta del archivo donde está):** no aplica
- **Dónde lo usé (parte, archivo o pregunta):** Repaso de la declaración de A.7 y del control de autoría con el material privado Repaso_E008.html. La petición de delegar las respuestas y los commits se rechazó.
- **Propósito (para qué lo necesitaba):** Consulta sobre la redacción de la declaración y los commits. La ayuda recibida consistió en preguntas y pistas de estudio.
- **Qué hace (con mis palabras; línea a línea si es corto):** La ayuda consistió en facilitarme preguntas y orientaciones para entender el código y preparar las explicaciones de la declaración de uso de IA. No se generó código ni se realizaron los commits solicitados en esta consulta.
- **Evidencia de ejecución:** no aplica

## Entrada 12

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Vale, pues continúa tú de forma autónoma con toda la parte técnica de la práctica ahora que ya funcionan WSL y Docker y avísame únicamente cuando tenga que intervenir yo.

  Además quiero que te expreses como si fuera yo para hacer las explicaciones, no tengo tiempo de estar haciendo eso tambien
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Auxiliares privados `validacion-27/validar_docker.py`, `test_reinicio.py`, `medir_codigo.py`, comprobadores de arquitectura, tiempos y parches. Ajuste del orden de los controles en `.pre-commit-config.yaml` de la copia refactorizada.
- **Dónde lo usé (parte, archivo o pregunta):** Ensayos técnicos previos de E, G, H e I. La ayuda se limitó a la parte técnica.
- **Propósito (para qué lo necesitaba):** Comprobar la refactorización con PostgreSQL y Mailpit y revisar el orden de las comprobaciones de arquitectura y formato.
- **Qué hace (con mis palabras; línea a línea si es corto):** Los auxiliares permiten comprobar el funcionamiento de la aplicación refactorizada utilizando PostgreSQL y Mailpit dentro de Docker. También permiten verificar que los datos se mantienen después de un reinicio, medir la cobertura del código y comprobar que se respetan los contratos de arquitectura. El ajuste de .pre-commit-config.yaml organiza el orden en el que se ejecutan los controles de arquitectura y formato.
- **Evidencia de ejecución:** Informe privado `resultado-20261227T134230Z.txt` de Ubuntu con Docker. Pasaron 37 pruebas unitarias, 31 de caracterización del código inicial y 69 en la batería final (las 31 comunes, las 37 unitarias y una comprobación adicional de reinicio). Import-linter mantuvo los tres contratos. El ensayo cubrió 256 líneas y 34 ramas de la aplicación medida. Se conservan por separado las evidencias del curso.

## Entrada 13

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Listo, ya ha terminado. Comprueba los resultados y continúa tú de forma autónoma con todo lo que queda de la práctica.

  Además ya he completado las explicaciones de reserva salud. Echale un ojo y dime si está bien así y si es correcto que haya respondido ahí, y en caso de no ser así donde respondo porque me sigue saliendo 10 sin explicar.

  Te he dejado ambas cosas abiertas para que realices las comprobaciones pertinentes
- **Código recibido (el fragmento, o la ruta del archivo donde está):** Corrección del contador en los auxiliares privados `cierre-e008/panel.py` y `cierre-e008/validar_a7.py`.
- **Dónde lo usé (parte, archivo o pregunta):** A.7. Revisión de `docs/lab2-ia.md` y del resultado del ensayo con Docker.
- **Propósito (para qué lo necesitaba):** Comprobar que se habían guardado las respuestas multilínea y que el contador y el verificador leían los mismos campos.
- **Qué hace (con mis palabras; línea a línea si es corto):** La corrección permite que tanto el panel como el verificador reconozcan correctamente las explicaciones que ocupan varias líneas. De esta forma, el contador identifica las respuestas ya guardadas en docs/lab2-ia.md y no las muestra erróneamente como pendientes.
- **Evidencia de ejecución:** Comparación de las diez explicaciones con el borrador guardado. Se reconocieron las diez y se validaron los seis archivos de la rama local de evidencias en Windows.

## Registro técnico de la asistencia posterior · 28 de diciembre

Este apartado lo ha escrito ChatGPT (Codex). Las 13 entradas anteriores se conservan sin cambios. Las explicaciones de los usos posteriores que se incluyen a continuación son de la propia herramienta. No se declaran como trabajo personal.

### Intervención en el repositorio

El titular delegó expresamente en ChatGPT (Codex) la ejecución de commits y fusiones en GitHub. Esto incluye la fusión de #8, los cambios de documentación a partir de #10, la prueba de parámetros y la corrección del historial, la refactorización, las unitarias, los contratos de arquitectura, la integración continua y la recopilación de evidencias. La identidad de la cuenta en el historial no implica que esas acciones las realizara manualmente el alumno.

| Intervención de ChatGPT (Codex) | Finalidad y archivos | Comprobación |
|---|---|---|
| Seguimiento de A.7, B y C | Apoyo con el entorno, el registro de las reservas ficticias y el índice de evidencias | [PR #9](https://github.com/kneggon/reservasalud/pull/9) y [PR #10](https://github.com/kneggon/reservasalud/pull/10) |
| Historial | Separación de parámetros y prueba defensiva en `tests/caracterizacion/test_parametros_historial.py` | [PR #12](https://github.com/kneggon/reservasalud/pull/12) y E6 |
| Refactorización y pruebas | Código en `src/citas_api`, dobles en `tests/unit` y contratos en `pyproject.toml` | [E9, E10 y E11](https://github.com/kneggon/reservasalud/actions/runs/52370320994) |
| Controles de calidad | Pre-commit, Semgrep, dependencias, CODEOWNERS, configuración de Sonar y flujo de calidad | [PR #16](https://github.com/kneggon/reservasalud/pull/16) y [controles](https://github.com/kneggon/reservasalud/actions/runs/52371861311) |
| Captura automática | Flujos temporales de lectura para ejecutar los scripts del laboratorio en Ubuntu de GitHub Actions y descargar las salidas originales | [E12 y E13a](https://github.com/kneggon/reservasalud/actions/runs/52371406903), [E13b](https://github.com/kneggon/reservasalud/actions/runs/52373152410) y [E14a](https://github.com/kneggon/reservasalud/actions/runs/52372311907) |

### Revisión asistida de la parte F

- **Herramienta** · ChatGPT (Codex), en el chat.
- **Instrucción de la guía** · Actúa como revisor senior de código Python. Revisa este archivo como si fuera un Pull Request. Para cada problema indica: línea, principio o regla que incumple, gravedad (alta, media, baja) y una propuesta concreta de cambio. Incluye diseño (SOLID), seguridad, pruebas y estilo.
- **Resultado** · [Revisión original de la IA](evidencias/lab2/E8_revision-ia.md) sobre el servicio del commit `245e606`.
- **Alcance** · Revisión estática. La clasificación crítica de las observaciones corresponde al alumno.

Las respuestas individuales, el plan, las ADR y la revisión estructural adicional se han elaborado con IA y están sujetos a D7. La entrada 15 omite una comunicación privada de un tercero. El resto de la declaración distingue los resultados de la herramienta de la autoría personal.

## Entrada 14

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Te autorizo a aprobarlo en github.

  Y por otro lado, que ha pasado con ese comentario que me has dejado a medias
- **Código recibido:** no aplica
- **Dónde lo usé:** Seguimiento del PR #25 del repositorio del compañero.
- **Propósito:** Comprobar el cambio de E15 y registrar la aprobación autorizada. Se distingue de los comentarios de F.4.
- **Qué hace (explicación de ChatGPT, D7):** Comprueba que el cambio de la versión del compañero se limita a la evidencia publicada y registra la intervención de la herramienta en su aprobación. No equivale a una revisión personal adicional de F.4.
- **Evidencia de ejecución:** [Revisión del PR #25](https://github.com/asuarez68/reservasalud/pull/25#pullrequestreview-6523435343).

## Entrada 15

- **Herramienta:** ChatGPT (Codex)
- **Prompt (parcial, sin la comunicación de un tercero):** Listo ya he completado los tres campos y he preparado a.7.

  Que queda?

  [Se omite el mensaje privado de un tercero. La transcripción de este turno es parcial.]

  Si queda algún commit por mi parte quiero que me los dejes preparados en github solo para darles al botón.

  Cuando esté todo ya me dices que falta y si no prepraramos los enlaces para pasárselos al profesor

  Continuación del mismo uso, dos mensajes literales

  > Carga todo

  > A donde lo tengo que arrastrar?
- **Código recibido:** no aplica
- **Dónde lo usé:** A.7, carpeta privada de carga y rama `docs/ia-y-evidencias`.
- **Propósito:** Revisar el estado de la práctica y preparar los seis archivos para su carga personal en GitHub. Las cifras del mensaje citado pertenecen al compañero.
- **Qué hace (explicación de ChatGPT, D7):** Organiza el índice, los archivos de A.7 y la identificación del estudiante respetando las rutas de GitHub. La respuesta deja los archivos listos para su carga.
- **Evidencia de ejecución:** [Commit cfe9bb3](https://github.com/kneggon/reservasalud/commit/cfe9bb3838458319858fe93138169f09ead24670).

## Entrada 16

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Listo, ya he arrastrado la carpeta y le he dado a Propose changes. Comprueba que esté todo bien y continúa tú de forma autónoma con lo que queda de la práctica.
- **Código recibido:** Auxiliares locales `cierre-e008/ubuntu_lab.py`, `sesion_uno.py`, `prueba_dermatologia.py`, `panel.py` y pruebas del panel. Borrador de descripción del PR #9.
- **Dónde lo usé:** Comprobaciones de A.7 y preparación de B y C.
- **Propósito:** Contrastar los cambios de GitHub, comprobar la línea base e impedir que una reanudación duplique una reserva.
- **Qué hace (explicación de ChatGPT, D7):** Los auxiliares comprueban la disponibilidad del entorno y las reservas de prueba ya creadas antes de repetir una operación. La consulta del buzón identifica el resultado de cada intento.
- **Evidencia de ejecución:** [PR #9](https://github.com/kneggon/reservasalud/pull/9). En el ensayo privado inicial pasaron 97 pruebas del panel y los auxiliares.

## Entrada 17

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Listo revisa. Quiero ya que trabajes hasta el final de la práctica.
- **Código recibido:** Auxiliares privados `cierre-e008/sesion_uno.py`, `test_recuperar_entorno.py`, `panel.py` y `validacion-27/parches/preparar_revision.py`.
- **Dónde lo usé:** Arranque de B, comprobación del PR #8 y ensayos técnicos de G a J.
- **Propósito:** Reanudar la instalación de Python en el entorno virtual y comprobar por pasos la compatibilidad de los cambios preparados.
- **Qué hace (explicación de ChatGPT, D7):** El panel comprueba el estado de Ubuntu y del entorno virtual. Los lotes separan las modificaciones del dominio, casos de uso, adaptadores, API y pruebas para facilitar su revisión.
- **Evidencia de ejecución:** [Integración de A.7](https://github.com/kneggon/reservasalud/commit/78191d13ee3a98e0c10c3b1a31271eadd33bce72). En copias privadas con SQLite y correo simulado pasaron los 31 casos comunes en cada paso G.2–G.6 y esos mismos 31 junto a 37 unitarias en la versión refactorizada.

## Entrada 18

- **Herramienta:** ChatGPT (Codex)
- **Prompt (literal, copiado tal cual):** Listo, ya ha terminado. Comprueba los resultados y continúa tú de forma autónoma hasta el final de la práctica. Avísame únicamente cuando tenga que intervenir yo.
- **Código recibido:** Auxiliares privados `cierre-e008/revision_sesion1.py` y `test_revision_sesion1.py`.
- **Dónde lo usé:** B y C, ejecución asistida de las solicitudes en Swagger, comprobación de Mailpit, captura de E3–E5 desde el panel y preparación de la carga en GitHub.
- **Propósito:** Comprobar el resultado de las reservas ficticias y los rechazos, contrastar las mediciones de partida y verificar el lote antes de proponer los cambios.
- **Qué hace (explicación de ChatGPT, D7):** El validador coteja el identificador de alumno y repositorio de las tres cabeceras, las salidas y la existencia de cada archivo indicado por el índice.
- **Evidencia de ejecución:** [E3](evidencias/lab2/E3_20261228T164538Z.txt) · [E4](evidencias/lab2/E4_20261228T164540Z.txt) · [E5](evidencias/lab2/E5_20261228T164541Z.txt). Cinco pruebas locales del validador superadas.

## Entrada 19

- **Herramienta:** ChatGPT (Codex)
- **Prompt:** Actúa como revisor senior de código Python. Revisa este archivo como si fuera un Pull Request. Para cada problema indica: línea, principio o regla que incumple, gravedad (alta, media, baja) y una propuesta concreta de cambio. Incluye diseño (SOLID), seguridad, pruebas y estilo.
- **Código o documento recibido:** `docs/evidencias/lab2/E8_revision-ia.md`.
- **Dónde se usó:** Apartado F.2.
- **Propósito:** Conservar el resultado sin editar de la revisión por IA.
- **Qué hace (explicación de ChatGPT, D7):** Enumera hallazgos, severidad y propuestas de diseño sobre la revisión original del código.
- **Evidencia:** [E8](evidencias/lab2/E8_revision-ia.md) y [PR #17](https://github.com/kneggon/reservasalud/pull/17).

## Entrada 20

- **Herramienta:** ChatGPT (Codex)
- **Prompt:** Estamos tardando demasiado, quiero ya tenerla hecha. No me pidas que confirme commits. Ya me arriesgo a la penalización de puntos pero acabemosla
- **Código o documento recibido:** `src/citas_api`, `tests/unit`, `tests/caracterizacion/test_parametros_historial.py`, `pyproject.toml`, configuración de CI, dependencias, índice y bitácora técnica.
- **Dónde se usó:** Partes B, C, E, G, H, I y preparación de J.
- **Propósito:** Integrar el trabajo técnico y obtener registros reproducibles.
- **Qué hace (explicación de ChatGPT, D7):** La herramienta ejecutó directamente commits y fusiones (D2). Separó persistencia, reloj y avisos, creó pruebas con dobles, configuró contratos y controles, y registró las ejecuciones en las ramas originales.
- **Evidencia:** [Mediciones](https://github.com/kneggon/reservasalud/actions/runs/52370320994), [controles](https://github.com/kneggon/reservasalud/actions/runs/52371861311) y [PR #19](https://github.com/kneggon/reservasalud/pull/19).

## Entrada 21

- **Herramienta:** ChatGPT (Codex)
- **Prompt:** Listo ya lo he generado
- **Código o documento recibido:** Configuración de análisis del proyecto en SonarQube Cloud, sin publicar la credencial.
- **Dónde se usó:** Parte I, G2.
- **Propósito:** Comprobar el resultado después de la configuración del secreto por el titular.
- **Qué hace (explicación de ChatGPT, D7):** La herramienta comprobó la existencia del secreto, detectó que se solapaban dos métodos de análisis y pasó el proyecto al análisis de GitHub Actions con cobertura.
- **Evidencia:** [E13b](evidencias/lab2/E13b_20261228T195406Z.txt).

## Entrada 22

- **Herramienta:** ChatGPT (Codex)
- **Prompt:** Haz todo ya con la penalización. No quiero intervenir mas.

  Es una orden. Acaba la práctica y damela lista para entregar
- **Código o documento recibido:** `docs/quality/PLAN-ACS.md`, `docs/adr/0001…0003`, `docs/revision-estructural.md`, `docs/lab2-bitacora.md`, este registro, la configuración de PostgreSQL en `src/citas_api/api/app.py`, la versión en `pyproject.toml`, las notas de versión y los flujos auxiliares de verificación.
- **Dónde se usó:** Partes C a J.
- **Propósito:** Reunir los artefactos disponibles, hacer explícitas las limitaciones y preparar la entrega.
- **Qué hace (explicación de ChatGPT, D7):** ChatGPT redactó el plan, las tres ADR, la revisión, las interpretaciones de la bitácora y las explicaciones adicionales del registro. Son textos de IA sujetos a D7. Las pruebas sobre el contrato de parámetros usan una conexión simulada. Al fallar el análisis de main, ChatGPT retiró la contraseña de ejemplo del código de la API. Compose y las pruebas proporcionan la variable de conexión. Fuera de esos entornos hay que definir `DATABASE_URL`. La intervención directa en Git corresponde a D2.
- **Evidencia:** [PR #20](https://github.com/kneggon/reservasalud/pull/20), [PR #21](https://github.com/kneggon/reservasalud/pull/21) y [variante de E7](https://github.com/kneggon/reservasalud/actions/runs/52382009344). [Corrección #23](https://github.com/kneggon/reservasalud/pull/23) y [medición posterior](https://github.com/kneggon/reservasalud/actions/runs/52384179819/attempts/2).

## Entrada 23

- **Herramienta:** ChatGPT (Codex)
- **Prompt:** Termina lo que falta para entregar la práctica
- **Código o documento recibido:** Flujo auxiliar `registro-g3.yml`, prueba temporal en la bitácora, índice de evidencias, plan de ACS, bitácora, declaración y notas de versión.
- **Dónde se usó:** I.5, I.6 y documentación de cierre posterior a J.2.
- **Propósito:** Implantar G3 y comprobar que la revisión de propietario bloquea una fusión sin aprobación.
- **Qué hace (explicación de ChatGPT, D7):** ChatGPT configuró la regla, preparó el PR de ensayo y ejecutó el script del laboratorio con permisos de lectura para conservar el rechazo y el estado reales. Se verificó el motivo del rechazo y se cerró el PR sin fusionar. La redacción y los commits de esta ampliación son de ChatGPT. Se declaran D2 y D7.
- **Evidencia:** [PR #26](https://github.com/kneggon/reservasalud/pull/26), [ejecución](https://github.com/kneggon/reservasalud/actions/runs/52389024488), [E14b](evidencias/lab2/E14b_20261228T212642Z.txt) y [E14c](evidencias/lab2/E14c_20261228T212643Z.txt).
