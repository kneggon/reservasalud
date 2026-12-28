"""Cancelación por HTTP en la versión refactorizada, sin base de datos ni correo."""

from datetime import datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from citas_api.api.app import Dependencias, crear_app
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

INICIO = datetime(2026, 11, 30, 10)
TELEFONO = "600111222"
ANTELACION_INSUFICIENTE = "Solo se puede cancelar con 24 horas de antelación"


@pytest.mark.parametrize(
    ("antelacion", "error"),
    [
        pytest.param(timedelta(hours=24, minutes=1), None, id="24h01-aceptada"),
        pytest.param(timedelta(hours=24), None, id="24h-exactas-aceptada"),
        pytest.param(
            timedelta(hours=23, minutes=59), ANTELACION_INSUFICIENTE, id="23h59-rechazada"
        ),
        pytest.param(timedelta(0), ANTELACION_INSUFICIENTE, id="inicio-exacto"),
        pytest.param(timedelta(minutes=-1), "La cita ya ha pasado", id="un-minuto-despues"),
    ],
)
def test_cancelacion_http_segun_antelacion(antelacion, error):
    reloj = RelojFijo(INICIO - timedelta(days=7))
    espia = NotificadorEspia()
    deps = Dependencias(RepositorioEnMemoria(), espia, reloj)
    with TestClient(crear_app(deps)) as cliente:
        reserva = cliente.post(
            "/citas",
            json={
                "paciente": "Paciente Prueba",
                "telefono": TELEFONO,
                "especialidad": "dermatologia",
                "inicio": INICIO.isoformat(),
            },
        )
        assert reserva.status_code == 201
        cita = reserva.json()
        assert cita["inicio"] == INICIO.isoformat()
        avisos = [
            (
                TELEFONO,
                "Cita confirmada",
                "ReservaSalud: cita de dermatologia el 30/11/2026 a las 10:00"
                f" con {cita['profesional']}. Ref. {cita['id']}",
            )
        ]
        assert espia.enviados == avisos

        # La reserva es idéntica en cada caso. Solo cambia el momento de la cancelación.
        reloj.momento = INICIO - antelacion
        respuesta = cliente.delete(f"/citas/{cita['id']}")

        if error is None:
            assert respuesta.status_code == 204
            assert respuesta.content == b""
            estado = "cancelada"
            avisos.append(
                (
                    TELEFONO,
                    "Cita cancelada",
                    "ReservaSalud: se ha cancelado su cita de dermatologia del "
                    f"30/11/2026 a las 10:00. Ref. {cita['id']}",
                )
            )
        else:
            assert respuesta.status_code == 409
            assert respuesta.json() == {"detail": error}
            estado = "activa"

        historial = cliente.get(f"/pacientes/{TELEFONO}/citas")
        assert historial.status_code == 200
        assert historial.json() == [{**cita, "estado": estado}]
        assert espia.enviados == avisos
