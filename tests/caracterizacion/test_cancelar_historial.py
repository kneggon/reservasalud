from tests.caracterizacion.conftest import dia_laborable, solicitud


def _reservar(cliente, **cambios):
    respuesta = cliente.post("/citas", json=solicitud(**cambios))
    assert respuesta.status_code == 201
    return respuesta.json()


def test_cancelar_con_antelacion_devuelve_204_y_avisa(cliente, buzon_sms):
    inicio = dia_laborable(hora=9, minuto=30)
    cita = _reservar(cliente, inicio=inicio.isoformat())
    buzon_sms.limpiar()

    r = cliente.delete(f"/citas/{cita['id']}")

    assert r.status_code == 204
    assert r.content == b""
    assert buzon_sms.mensajes() == [
        {
            "para": "34600111222@sms.reservasalud.test",
            "asunto": "Cita cancelada",
            "texto": (
                f"ReservaSalud: se ha cancelado su cita de dermatologia del {inicio:%d/%m/%Y} "
                "a las 09:30. Ref. 1"
            ),
        }
    ]


def test_cancelar_dos_veces_no_duplica_el_aviso(cliente, buzon_sms):
    cita = _reservar(cliente)
    ruta = f"/citas/{cita['id']}"
    assert cliente.delete(ruta).status_code == 204

    r = cliente.delete(ruta)

    assert r.status_code == 409
    assert r.json() == {"detail": "La cita ya estaba cancelada"}
    asuntos = [m["asunto"] for m in buzon_sms.mensajes()]
    assert sorted(asuntos) == ["Cita cancelada", "Cita confirmada"]


def test_cancelar_una_cita_inexistente_devuelve_404(cliente, buzon_sms):
    r = cliente.delete("/citas/999")

    assert r.status_code == 404
    assert r.json() == {"detail": "La cita no existe"}
    assert buzon_sms.mensajes() == []


def test_cancelar_libera_el_hueco_del_profesional(cliente):
    inicio = dia_laborable().isoformat()
    primera = _reservar(cliente, inicio=inicio)
    assert cliente.delete(f"/citas/{primera['id']}").status_code == 204

    segunda = _reservar(cliente, inicio=inicio, telefono="600111333")

    assert segunda["id"] != primera["id"]
    assert segunda["profesional"] == primera["profesional"] == "Dr. Pablo Santos"


def test_historial_por_fecha_con_estado_y_sin_citas_de_otros_pacientes(cliente):
    posterior = _reservar(cliente, inicio=dia_laborable(dias_vista=14).isoformat())
    anterior = _reservar(cliente, inicio=dia_laborable(dias_vista=7).isoformat())
    _reservar(cliente, telefono="600111333")
    assert cliente.delete(f"/citas/{anterior['id']}").status_code == 204

    r = cliente.get("/pacientes/+34600111222/citas")

    assert r.status_code == 200
    assert r.json() == [
        {**anterior, "estado": "cancelada"},
        {**posterior, "estado": "activa"},
    ]


def test_historial_de_paciente_sin_citas(cliente):
    _reservar(cliente)

    r = cliente.get("/pacientes/600777888/citas")

    assert r.status_code == 200
    assert r.json() == []


def test_especialidades_y_duraciones(cliente):
    r = cliente.get("/especialidades")

    assert r.status_code == 200
    assert r.json() == [
        {"especialidad": "cardiologia", "duracion_min": 45},
        {"especialidad": "dermatologia", "duracion_min": 30},
        {"especialidad": "medicina_general", "duracion_min": 30},
    ]
