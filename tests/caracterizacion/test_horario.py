from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    ("hora", "minuto", "error"),
    [
        pytest.param(7, 45, "Fuera del horario de consulta", id="07:45"),
        pytest.param(8, 0, None, id="08:00"),
        pytest.param(8, 15, None, id="08:15"),
        pytest.param(12, 0, None, id="12:00"),
        pytest.param(12, 1, "Las citas empiezan cada 15 minutos", id="12:01"),
        pytest.param(19, 15, None, id="19:15"),
        pytest.param(19, 30, None, id="19:30"),
        pytest.param(19, 45, "Fuera del horario de consulta", id="19:45"),
    ],
)
def test_horario_de_consulta(cliente, buzon_sms, hora, minuto, error):
    inicio = dia_laborable(hora=hora, minuto=minuto)

    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    if error is not None:
        assert r.status_code == 422
        assert r.json() == {"detail": error}
        assert buzon_sms.mensajes() == []
    else:
        assert r.status_code == 201
        assert r.json()["inicio"] == inicio.isoformat()
        assert r.json()["fin"] == (inicio + timedelta(minutes=30)).isoformat()
        assert len(buzon_sms.mensajes()) == 1


@pytest.mark.parametrize("dia", [5, 6], ids=["sabado", "domingo"])
def test_no_hay_consulta_en_fin_de_semana(cliente, buzon_sms, dia):
    laborable = dia_laborable()
    inicio = laborable + timedelta(days=dia - laborable.weekday())

    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert r.status_code == 422
    assert r.json() == {"detail": "La consulta no abre en fin de semana"}
    assert buzon_sms.mensajes() == []


def test_cardiologia_de_las_1930_termina_a_las_2015(cliente, buzon_sms):
    inicio = dia_laborable(hora=19, minuto=30)
    datos = solicitud(especialidad="cardiologia", inicio=inicio.isoformat())

    r = cliente.post("/citas", json=datos)

    assert r.status_code == 201
    assert r.json()["fin"] == inicio.replace(hour=20, minute=15).isoformat()
    assert len(buzon_sms.mensajes()) == 1
