"""Configuración de dependencias y rutas HTTP de ReservaSalud."""

import os
from dataclasses import dataclass
from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Request, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from citas_api.aplicacion.citas import CancelarCita, ConsultarHistorial, ReservarCita
from citas_api.dominio.errores import (
    CitaNoEncontrada,
    DatosNoValidos,
    ErrorDeDominio,
    OperacionNoPermitida,
    SinDisponibilidad,
)
from citas_api.dominio.modelos import DURACIONES, Cita
from citas_api.dominio.puertos import Notificador, Reloj, RepositorioCitas

ESTADOS_HTTP = {
    DatosNoValidos: 422,
    SinDisponibilidad: 409,
    OperacionNoPermitida: 409,
    CitaNoEncontrada: 404,
}


@dataclass
class Dependencias:
    repo: RepositorioCitas
    notificador: Notificador
    reloj: Reloj


class SolicitudCita(BaseModel):
    paciente: str
    telefono: str
    especialidad: str
    inicio: str


def _cita_json(cita: Cita, con_estado: bool = False) -> dict:
    datos = {
        "id": cita.id,
        "profesional": cita.profesional.nombre,
        "especialidad": cita.especialidad,
        "inicio": cita.inicio.isoformat(),
        "fin": cita.fin.isoformat(),
    }
    if con_estado:
        datos["estado"] = cita.estado
    return datos


def dependencias_de_produccion() -> Dependencias:
    from sqlalchemy import create_engine

    from citas_api.adaptadores.notificador_smtp import NotificadorSMTP
    from citas_api.adaptadores.reloj_sistema import RelojSistema
    from citas_api.adaptadores.repositorio_sql import RepositorioCitasSQL

    # Los puertos por defecto son los del equipo. Dentro de Docker los define Compose.
    url = os.environ.get(
        "DATABASE_URL",
        "postgresql+psycopg://reservasalud:reservasalud@localhost:15432/reservasalud",
    )
    repo = RepositorioCitasSQL(create_engine(url))
    repo.crear_esquema()
    notificador = NotificadorSMTP(
        os.environ.get("SMTP_HOST", "localhost"), int(os.environ.get("SMTP_PORT", "11025"))
    )
    return Dependencias(repo, notificador, RelojSistema())


def _error_de_dominio(_: Request, exc: Exception) -> JSONResponse:
    estado = ESTADOS_HTTP.get(type(exc), 400)
    return JSONResponse(status_code=estado, content={"detail": str(exc)})


def _deps(request: Request) -> Dependencias:
    return request.app.state.deps


Deps = Annotated[Dependencias, Depends(_deps)]


def reservar_cita(deps: Deps) -> ReservarCita:
    return ReservarCita(deps.repo, deps.notificador, deps.reloj)


def cancelar_cita(deps: Deps) -> CancelarCita:
    return CancelarCita(deps.repo, deps.notificador, deps.reloj)


def consultar_historial(deps: Deps) -> ConsultarHistorial:
    return ConsultarHistorial(deps.repo)


rutas = APIRouter()


@rutas.get("/salud")
def salud() -> dict:
    return {"estado": "ok"}


@rutas.get("/especialidades")
def especialidades() -> list[dict]:
    return [{"especialidad": e, "duracion_min": d} for e, d in DURACIONES.items()]


@rutas.post("/citas", status_code=201)
def reservar(
    solicitud: SolicitudCita, caso: Annotated[ReservarCita, Depends(reservar_cita)]
) -> dict:
    return _cita_json(caso(**solicitud.model_dump()))


@rutas.delete("/citas/{cita_id}", status_code=204)
def cancelar(cita_id: int, caso: Annotated[CancelarCita, Depends(cancelar_cita)]) -> Response:
    caso(cita_id)
    return Response(status_code=204)


@rutas.get("/pacientes/{telefono}/citas")
def historial(
    telefono: str, caso: Annotated[ConsultarHistorial, Depends(consultar_historial)]
) -> list[dict]:
    return [_cita_json(cita, con_estado=True) for cita in caso(telefono)]


def crear_app(deps: Dependencias) -> FastAPI:
    app = FastAPI(title="ReservaSalud · citas-api", version="1.0.0")
    app.state.deps = deps
    app.add_exception_handler(ErrorDeDominio, _error_de_dominio)
    app.include_router(rutas)
    return app
