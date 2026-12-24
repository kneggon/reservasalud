from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cardiologia_dura_45_minutos(cliente):
    inicio = dia_laborable(hora=9)
    datos = solicitud(especialidad="cardiologia", inicio=inicio.isoformat())

    r = cliente.post("/citas", json=datos)

    assert r.status_code == 201
    assert r.json() == {
        "id": 1,
        "profesional": "Dra. Lucía Ferrer",
        "especialidad": "cardiologia",
        "inicio": inicio.isoformat(),
        "fin": (inicio + timedelta(minutes=45)).isoformat(),
    }


def test_mismo_inicio_asigna_los_dos_dermatologos_en_orden(cliente):
    datos = solicitud()
    otra = {**datos, "paciente": "Paciente Prueba Dos", "telefono": "+34600111333"}

    primera = cliente.post("/citas", json=datos)
    segunda = cliente.post("/citas", json=otra)

    assert primera.status_code == segunda.status_code == 201
    assert primera.json()["profesional"] == "Dr. Pablo Santos"
    assert segunda.json()["profesional"] == "Dra. Elena Vidal"


def test_tercera_reserva_de_dermatologia_sin_hueco_no_envia_sms(cliente, buzon_sms):
    datos = solicitud()
    for tel in ("600111333", "600111444"):
        assert cliente.post("/citas", json={**datos, "telefono": tel}).status_code == 201

    r = cliente.post("/citas", json=datos)

    assert r.status_code == 409
    assert r.json() == {"detail": "No hay profesionales libres"}
    assert len(buzon_sms.mensajes()) == 2
    assert cliente.get("/pacientes/+34600111222/citas").json() == []


def test_telefono_con_espacios_se_normaliza_en_sms_e_historial(cliente, buzon_sms):
    datos = solicitud(telefono="+34 600 111 222")

    r = cliente.post("/citas", json=datos)

    assert r.status_code == 201
    assert [sms["para"] for sms in buzon_sms.mensajes()] == ["34600111222@sms.reservasalud.test"]
    for telefono in ("+34600111222", "+34 600 111 222"):
        historial = cliente.get(f"/pacientes/{telefono}/citas")
        assert historial.status_code == 200
        assert historial.json() == [{**r.json(), "estado": "activa"}]


def test_texto_del_sms_de_confirmacion(cliente, buzon_sms):
    inicio = dia_laborable(hora=11, minuto=15)
    datos = solicitud(especialidad="medicina_general", inicio=inicio.isoformat())

    r = cliente.post("/citas", json=datos)

    assert r.status_code == 201
    assert buzon_sms.mensajes() == [
        {
            "para": "34600111222@sms.reservasalud.test",
            "asunto": "Cita confirmada",
            "texto": (
                f"ReservaSalud: cita de medicina_general el {inicio:%d/%m/%Y} "
                "a las 11:15 con Dr. Javier Ortega. Ref. 1"
            ),
        }
    ]


@pytest.mark.parametrize(
    ("cambios", "detalle"),
    [
        ({"especialidad": "traumatologia"}, "Especialidad desconocida"),
        ({"paciente": ""}, "Faltan datos del paciente"),
        ({"telefono": "60011122"}, "Teléfono no válido"),
        ({"telefono": "600-111-222"}, "Teléfono no válido"),
        ({"inicio": "sin fecha"}, "Fecha no válida"),
        ({"inicio": "2001-01-08T10:00:00"}, "No se puede reservar en el pasado"),
    ],
    ids=["especialidad", "paciente-vacio", "telefono-corto", "guiones", "formato", "pasado"],
)
def test_datos_no_validos_devuelven_422_sin_sms(cliente, buzon_sms, cambios, detalle):
    r = cliente.post("/citas", json=solicitud(**cambios))

    assert r.status_code == 422
    assert r.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


def test_cardiologia_admite_dos_citas_solapadas_con_la_misma_profesional(cliente, buzon_sms):
    inicial = dia_laborable(hora=10)
    siguiente = inicial + timedelta(minutes=15)
    a = solicitud(especialidad="cardiologia", inicio=inicial.isoformat())
    b = solicitud(especialidad="cardiologia", inicio=siguiente.isoformat(), telefono="600111333")

    primera = cliente.post("/citas", json=a)
    segunda = cliente.post("/citas", json=b)

    # La versión 0.9 acepta este solapamiento porque solo compara las horas de inicio.
    assert primera.status_code == segunda.status_code == 201
    assert primera.json()["fin"] == (inicial + timedelta(minutes=45)).isoformat()
    assert primera.json()["profesional"] == segunda.json()["profesional"] == "Dra. Lucía Ferrer"
    assert len(buzon_sms.mensajes()) == 2
