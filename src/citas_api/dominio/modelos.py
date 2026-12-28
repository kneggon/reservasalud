"""Profesionales, citas y condiciones para reservar o cancelar."""

from dataclasses import dataclass, replace
from datetime import datetime, time, timedelta
from typing import Self

from citas_api.dominio.errores import DatosNoValidos, OperacionNoPermitida

DURACIONES = {"cardiologia": 45, "dermatologia": 30, "medicina_general": 30}
APERTURA = time(8, 0)
ULTIMO_INICIO = time(19, 30)
PASO_MINUTOS = 15
ANTELACION_CANCELAR = timedelta(hours=24)


@dataclass(frozen=True)
class Profesional:
    id: int
    nombre: str
    especialidad: str


@dataclass(frozen=True)
class Cita:
    id: int | None
    profesional: Profesional
    paciente: str
    telefono: str
    especialidad: str
    inicio: datetime
    fin: datetime
    estado: str = "activa"

    def cancelada(self) -> Self:
        return replace(self, estado="cancelada")


def normalizar_telefono(telefono: str) -> str:
    tel = telefono.replace(" ", "")
    digitos = tel.lstrip("+")
    if not digitos.isdigit() or len(digitos) < 9:
        raise DatosNoValidos("Teléfono no válido")
    return tel


def _validar_inicio(inicio_texto: str, ahora: datetime) -> datetime:
    try:
        inicio = datetime.fromisoformat(inicio_texto)
    except ValueError as exc:
        raise DatosNoValidos("Fecha no válida") from exc
    if inicio < ahora:
        raise DatosNoValidos("No se puede reservar en el pasado")
    if inicio.weekday() >= 5:
        raise DatosNoValidos("La consulta no abre en fin de semana")
    if inicio.minute % PASO_MINUTOS != 0 or inicio.second != 0:
        raise DatosNoValidos("Las citas empiezan cada 15 minutos")
    if not APERTURA <= inicio.time() <= ULTIMO_INICIO:
        raise DatosNoValidos("Fuera del horario de consulta")
    return inicio


def validar_solicitud(
    paciente: str, telefono: str, especialidad: str, inicio_texto: str, ahora: datetime
) -> tuple[str, datetime, datetime]:
    """Valida la reserva y devuelve el teléfono normalizado, el inicio y el fin."""
    if especialidad not in DURACIONES:
        raise DatosNoValidos("Especialidad desconocida")
    if not paciente or not telefono:
        raise DatosNoValidos("Faltan datos del paciente")
    tel = normalizar_telefono(telefono)
    inicio = _validar_inicio(inicio_texto, ahora)
    fin = inicio + timedelta(minutes=DURACIONES[especialidad])
    return tel, inicio, fin


def comprobar_cancelable(cita: Cita, ahora: datetime) -> None:
    if cita.estado != "activa":
        raise OperacionNoPermitida("La cita ya estaba cancelada")
    if cita.inicio < ahora:
        raise OperacionNoPermitida("La cita ya ha pasado")
    if cita.inicio - ahora < ANTELACION_CANCELAR:
        raise OperacionNoPermitida("Solo se puede cancelar con 24 horas de antelación")
