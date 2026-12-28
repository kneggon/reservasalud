"""Contratos HTTP de consulta y entradas inválidas, sin servicios externos."""

from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from citas_api.api.app import Dependencias, crear_app
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria


@pytest.fixture
def consulta():
    deps = Dependencias(
        RepositorioEnMemoria(), NotificadorEspia(), RelojFijo(datetime(2026, 11, 23, 9))
    )
    with TestClient(crear_app(deps)) as cliente:
        yield cliente, deps


@pytest.mark.parametrize(
    ("campo", "valor", "detalle"),
    [
        ("paciente", "", "Faltan datos del paciente"),
        ("telefono", "", "Faltan datos del paciente"),
        ("inicio", "2026-02-30T10:00:00", "Fecha no válida"),
        ("inicio", "lunes", "Fecha no válida"),
    ],
)
def test_reserva_invalida_no_persiste_ni_avisa(consulta, campo, valor, detalle):
    cliente, deps = consulta
    datos = {
        "paciente": "Paciente de prueba",
        "telefono": "600111222",
        "especialidad": "cardiologia",
        "inicio": "2026-11-30T10:00:00",
    }
    datos[campo] = valor

    respuesta = cliente.post("/citas", json=datos)

    assert respuesta.status_code == 422
    assert respuesta.json() == {"detail": detalle}
    assert deps.repo.obtener(1) is None
    assert deps.notificador.enviados == []


def test_salud_y_duraciones_publicadas(consulta):
    cliente, _ = consulta
    salud = cliente.get("/salud")
    assert salud.status_code == 200
    assert salud.json() == {"estado": "ok"}

    catalogo = cliente.get("/especialidades")
    assert catalogo.status_code == 200
    assert sorted(catalogo.json(), key=lambda e: e["especialidad"]) == [
        {"especialidad": "cardiologia", "duracion_min": 45},
        {"especialidad": "dermatologia", "duracion_min": 30},
        {"especialidad": "medicina_general", "duracion_min": 30},
    ]
