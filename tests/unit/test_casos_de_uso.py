"""Reglas de reserva y cancelación sin servicios externos."""

from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.citas import CancelarCita, ConsultarHistorial, ReservarCita
from citas_api.dominio.errores import (
    CitaNoEncontrada,
    DatosNoValidos,
    OperacionNoPermitida,
    SinDisponibilidad,
)
from citas_api.dominio.modelos import Cita
from tests.unit.dobles import PROFESIONALES, NotificadorEspia, RelojFijo, RepositorioEnMemoria

AHORA = datetime(2026, 11, 23, 9)
LUNES_10 = datetime(2026, 11, 30, 10)


@pytest.fixture
def repo():
    return RepositorioEnMemoria()


@pytest.fixture
def espia():
    return NotificadorEspia()


@pytest.fixture
def reloj():
    return RelojFijo(AHORA)


@pytest.fixture
def reservar(repo, espia, reloj):
    return ReservarCita(repo, espia, reloj)


@pytest.fixture
def cancelar(repo, espia, reloj):
    return CancelarCita(repo, espia, reloj)


def _cita_guardada(
    repo: RepositorioEnMemoria,
    inicio: datetime = LUNES_10,
    telefono: str = "600111222",
) -> Cita:
    return repo.guardar(
        Cita(
            None,
            PROFESIONALES[2],
            "Paciente Uno",
            telefono,
            "dermatologia",
            inicio,
            inicio + timedelta(minutes=30),
        )
    )


def test_reserva_asigna_primer_profesional_libre_y_notifica(reservar, repo, espia):
    cita = reservar("Paciente Uno", "600 111 222", "dermatologia", LUNES_10.isoformat())

    assert (cita.id, cita.profesional.nombre) == (1, "Dr. Pablo Santos")
    assert cita.fin == datetime(2026, 11, 30, 10, 30)
    assert repo.obtener(cita.id) == cita
    assert espia.enviados == [
        (
            "600111222",
            "Cita confirmada",
            "ReservaSalud: cita de dermatologia el 30/11/2026 a las 10:00"
            " con Dr. Pablo Santos. Ref. 1",
        )
    ]


def test_segunda_reserva_a_la_misma_hora_va_al_siguiente(reservar, espia):
    primera = reservar("A", "600111222", "dermatologia", LUNES_10.isoformat())
    segunda = reservar("B", "600111333", "dermatologia", LUNES_10.isoformat())

    assert (primera.profesional.id, segunda.profesional.id) == (4, 5)
    assert len(espia.enviados) == 2


def test_sin_profesionales_libres_no_guarda_ni_notifica(reservar, repo, espia):
    reservar("A", "600111222", "dermatologia", LUNES_10.isoformat())
    reservar("B", "600111333", "dermatologia", LUNES_10.isoformat())

    with pytest.raises(SinDisponibilidad, match="No hay profesionales libres"):
        reservar("C", "600111444", "dermatologia", LUNES_10.isoformat())

    assert repo.historial("600111444") == []
    assert len(espia.enviados) == 2


def test_reserva_sin_profesionales_de_la_especialidad_no_notifica(espia, reloj):
    repo = RepositorioEnMemoria(profesionales=[])
    reservar = ReservarCita(repo, espia, reloj)

    with pytest.raises(SinDisponibilidad):
        reservar("A", "600111222", "dermatologia", LUNES_10.isoformat())

    assert repo.historial("600111222") == []
    assert espia.enviados == []


def test_cardiologia_dura_45_minutos(reservar):
    cita = reservar("A", "600111222", "cardiologia", LUNES_10.isoformat())

    assert cita.fin == LUNES_10 + timedelta(minutes=45)


@pytest.mark.parametrize(
    ("hora", "minuto", "mensaje"),
    [
        pytest.param(7, 45, "Fuera del horario de consulta", id="antes-07:45"),
        pytest.param(8, 0, None, id="apertura-08:00"),
        pytest.param(8, 15, None, id="primer-paso-08:15"),
        pytest.param(12, 1, "Las citas empiezan cada 15 minutos", id="fuera-de-paso-12:01"),
        pytest.param(19, 30, None, id="ultimo-inicio-19:30"),
        pytest.param(19, 45, "Fuera del horario de consulta", id="despues-19:45"),
    ],
)
def test_limites_del_horario(reservar, repo, espia, hora, minuto, mensaje):
    inicio = LUNES_10.replace(hour=hora, minute=minuto)

    if mensaje is None:
        cita = reservar("A", "600111222", "dermatologia", inicio.isoformat())
        assert cita.inicio == inicio
        assert repo.obtener(cita.id) == cita
        assert len(espia.enviados) == 1
    else:
        with pytest.raises(DatosNoValidos, match=mensaje):
            reservar("A", "600111222", "dermatologia", inicio.isoformat())
        assert repo.historial("600111222") == []
        assert espia.enviados == []


@pytest.mark.parametrize("dia", [28, 29], ids=["sabado", "domingo"])
def test_no_se_reserva_en_fin_de_semana(reservar, repo, espia, dia):
    inicio = LUNES_10.replace(day=dia)

    with pytest.raises(DatosNoValidos, match="La consulta no abre en fin de semana"):
        reservar("A", "600111222", "dermatologia", inicio.isoformat())

    assert repo.historial("600111222") == []
    assert espia.enviados == []


@pytest.mark.parametrize(
    ("cambios", "mensaje"),
    [
        pytest.param({"telefono": "60011122"}, "Teléfono no válido", id="telefono-corto"),
        pytest.param(
            {"especialidad": "traumatologia"}, "Especialidad desconocida", id="especialidad"
        ),
        pytest.param(
            {"inicio": "2026-11-23T08:45:00"}, "No se puede reservar en el pasado", id="pasado"
        ),
    ],
)
def test_solicitud_invalida_no_guarda_ni_notifica(reservar, repo, espia, cambios, mensaje):
    datos = {
        "paciente": "A",
        "telefono": "600111222",
        "especialidad": "dermatologia",
        "inicio": LUNES_10.isoformat(),
    }
    datos.update(cambios)

    with pytest.raises(DatosNoValidos, match=mensaje):
        reservar(**datos)

    assert repo.historial("600111222") == []
    assert espia.enviados == []


def test_cancelar_cita_activa_actualiza_estado_y_notifica(repo, espia, cancelar):
    cita = _cita_guardada(repo)

    cancelar(cita.id)

    assert repo.obtener(cita.id) == cita.cancelada()
    assert espia.enviados == [
        (
            "600111222",
            "Cita cancelada",
            "ReservaSalud: se ha cancelado su cita de dermatologia del "
            "30/11/2026 a las 10:00. Ref. 1",
        )
    ]


def test_cancelar_cita_inexistente_no_notifica(repo, espia, cancelar):
    with pytest.raises(CitaNoEncontrada, match="La cita no existe"):
        cancelar(999)

    assert repo.obtener(999) is None
    assert espia.enviados == []


def test_cancelar_cita_pasada_conserva_estado_y_no_notifica(repo, espia, reloj, cancelar):
    cita = _cita_guardada(repo)
    reloj.momento = cita.inicio + timedelta(minutes=1)

    with pytest.raises(OperacionNoPermitida, match="La cita ya ha pasado"):
        cancelar(cita.id)

    assert repo.obtener(cita.id) == cita
    assert espia.enviados == []


def test_cancelar_dos_veces_no_duplica_el_aviso(repo, espia, cancelar):
    cita = _cita_guardada(repo)
    cancelar(cita.id)

    with pytest.raises(OperacionNoPermitida, match="La cita ya estaba cancelada"):
        cancelar(cita.id)

    assert repo.obtener(cita.id) == cita.cancelada()
    assert [asunto for _, asunto, _ in espia.enviados] == ["Cita cancelada"]


@pytest.mark.parametrize(
    ("antelacion", "permitida"),
    [
        pytest.param(timedelta(hours=24, minutes=1), True, id="24h01min"),
        pytest.param(timedelta(hours=24), True, id="24h-exactas"),
        pytest.param(timedelta(hours=23, minutes=59), False, id="23h59min"),
    ],
)
def test_umbral_de_cancelacion_24_horas(repo, espia, reloj, cancelar, antelacion, permitida):
    cita = _cita_guardada(repo)
    reloj.momento = cita.inicio - antelacion

    if permitida:
        cancelar(cita.id)
        assert repo.obtener(cita.id) == cita.cancelada()
        assert [asunto for _, asunto, _ in espia.enviados] == ["Cita cancelada"]
    else:
        with pytest.raises(OperacionNoPermitida, match="24 horas de antelación"):
            cancelar(cita.id)
        assert repo.obtener(cita.id) == cita
        assert espia.enviados == []


def test_cancelar_libera_hueco_del_profesional(reservar, cancelar, espia):
    primera = reservar("A", "600111222", "dermatologia", LUNES_10.isoformat())
    cancelar(primera.id)

    segunda = reservar("B", "600111333", "dermatologia", LUNES_10.isoformat())

    assert segunda.id != primera.id
    assert segunda.profesional == primera.profesional
    assert [asunto for _, asunto, _ in espia.enviados] == [
        "Cita confirmada",
        "Cita cancelada",
        "Cita confirmada",
    ]


def test_historial_normaliza_telefono_y_orden_persiste_canceladas(repo, cancelar):
    posterior = _cita_guardada(repo, inicio=LUNES_10 + timedelta(days=7))
    anterior = _cita_guardada(repo)
    _cita_guardada(repo, telefono="600111333")
    cancelar(anterior.id)

    historial = ConsultarHistorial(repo)("600 111 222")

    assert historial == [anterior.cancelada(), posterior]
