"""Reserva, cancelación y consulta del historial de citas."""

from citas_api.dominio.agenda import Franja, solapa
from citas_api.dominio.errores import CitaNoEncontrada, SinDisponibilidad
from citas_api.dominio.modelos import Cita, comprobar_cancelable, validar_solicitud
from citas_api.dominio.puertos import Notificador, Reloj, RepositorioCitas


class ReservarCita:
    def __init__(self, repo: RepositorioCitas, notificador: Notificador, reloj: Reloj):
        self._repo = repo
        self._notificador = notificador
        self._reloj = reloj

    def __call__(self, paciente: str, telefono: str, especialidad: str, inicio: str) -> Cita:
        tel, ini, fin = validar_solicitud(
            paciente, telefono, especialidad, inicio, self._reloj.ahora()
        )
        for prof in self._repo.profesionales_de(especialidad):
            nueva = Franja(prof.id, ini, fin)
            ocupadas = (
                Franja(prof.id, c.inicio, c.fin) for c in self._repo.citas_activas_de(prof.id)
            )
            if any(solapa(nueva, franja) for franja in ocupadas):
                continue
            cita = self._repo.guardar(Cita(None, prof, paciente, tel, especialidad, ini, fin))
            self._notificador.enviar(
                tel,
                "Cita confirmada",
                f"ReservaSalud: cita de {especialidad} el {ini:%d/%m/%Y} a las {ini:%H:%M}"
                f" con {prof.nombre}. Ref. {cita.id}",
            )
            return cita
        raise SinDisponibilidad("No hay profesionales libres")


class CancelarCita:
    def __init__(self, repo: RepositorioCitas, notificador: Notificador, reloj: Reloj):
        self._repo = repo
        self._notificador = notificador
        self._reloj = reloj

    def __call__(self, cita_id: int) -> None:
        cita = self._repo.obtener(cita_id)
        if cita is None:
            raise CitaNoEncontrada("La cita no existe")
        comprobar_cancelable(cita, self._reloj.ahora())
        self._repo.actualizar(cita.cancelada())
        self._notificador.enviar(
            cita.telefono,
            "Cita cancelada",
            f"ReservaSalud: se ha cancelado su cita de {cita.especialidad} del "
            f"{cita.inicio:%d/%m/%Y} a las {cita.inicio:%H:%M}. Ref. {cita_id}",
        )


class ConsultarHistorial:
    def __init__(self, repo: RepositorioCitas):
        self._repo = repo

    def __call__(self, telefono: str) -> list[Cita]:
        return self._repo.historial(telefono.replace(" ", ""))
