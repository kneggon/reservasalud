"""Traducción HTTP de errores de dominio con dependencias en memoria."""

from datetime import datetime

from fastapi.testclient import TestClient

from citas_api.api.app import Dependencias, crear_app
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria


def _cliente() -> tuple[TestClient, NotificadorEspia]:
    espia = NotificadorEspia()
    deps = Dependencias(RepositorioEnMemoria(), espia, RelojFijo(datetime(2026, 11, 23, 9)))
    return TestClient(crear_app(deps)), espia


def test_cancelar_cita_inexistente_devuelve_404():
    cliente, espia = _cliente()

    respuesta = cliente.delete("/citas/999")

    assert respuesta.status_code == 404
    assert respuesta.json() == {"detail": "La cita no existe"}
    assert espia.enviados == []


def test_reserva_invalida_devuelve_422():
    cliente, espia = _cliente()

    respuesta = cliente.post(
        "/citas",
        json={
            "paciente": "A",
            "telefono": "600111222",
            "especialidad": "traumatologia",
            "inicio": "2026-11-30T10:00:00",
        },
    )

    assert respuesta.status_code == 422
    assert respuesta.json() == {"detail": "Especialidad desconocida"}
    assert espia.enviados == []
