"""Puertos para guardar citas, enviar avisos y consultar la hora."""

from datetime import datetime
from typing import Protocol

from citas_api.dominio.modelos import Cita, Profesional


class RepositorioCitas(Protocol):
    def profesionales_de(self, especialidad: str) -> list[Profesional]: ...

    def citas_activas_de(self, profesional_id: int) -> list[Cita]: ...

    def guardar(self, cita: Cita) -> Cita: ...

    def obtener(self, cita_id: int) -> Cita | None: ...

    def actualizar(self, cita: Cita) -> None: ...

    def historial(self, telefono: str) -> list[Cita]: ...


class Notificador(Protocol):
    def enviar(self, telefono: str, asunto: str, texto: str) -> None: ...


class Reloj(Protocol):
    def ahora(self) -> datetime: ...
