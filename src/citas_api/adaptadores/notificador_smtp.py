import smtplib
from email.message import EmailMessage


class NotificadorSMTP:
    def __init__(self, host: str, puerto: int):
        self._host = host
        self._puerto = puerto

    def enviar(self, telefono: str, asunto: str, texto: str) -> None:
        mensaje = EmailMessage()
        mensaje["From"] = "avisos@reservasalud.test"
        mensaje["To"] = f"{telefono.lstrip('+')}@sms.reservasalud.test"
        mensaje["Subject"] = asunto
        mensaje.set_content(texto)
        with smtplib.SMTP(self._host, self._puerto, timeout=10) as smtp:
            smtp.send_message(mensaje)
