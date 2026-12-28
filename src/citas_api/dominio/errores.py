"""Errores de las operaciones con citas."""


class ErrorDeDominio(Exception):
    """Regla de negocio incumplida."""


class DatosNoValidos(ErrorDeDominio):
    """Faltan datos de la reserva o alguno es incorrecto."""


class SinDisponibilidad(ErrorDeDominio):
    """No quedan profesionales libres en la franja solicitada."""


class CitaNoEncontrada(ErrorDeDominio):
    """La referencia no identifica ninguna cita."""


class OperacionNoPermitida(ErrorDeDominio):
    """El estado o la fecha de la cita impiden cancelarla."""
