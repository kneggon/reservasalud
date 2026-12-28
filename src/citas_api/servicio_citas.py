"""Servicio de citas de ReservaSalud (versión 0.9, heredada).

Lo escribió el equipo fundador en un fin de semana para la demo con la
clínica piloto. Funciona y está en producción, pero nadie se atreve a tocarlo.
"""

import os
import smtplib
from datetime import datetime, time, timedelta
from email.message import EmailMessage

from fastapi import HTTPException
from sqlalchemy import create_engine, text

DURACIONES = {"cardiologia": 45, "dermatologia": 30, "medicina_general": 30}

PROFESIONALES = [
    ("Dra. Lucía Ferrer", "cardiologia"),
    ("Dr. Andrés Molina", "cardiologia"),
    ("Dra. Carmen Ibáñez", "cardiologia"),
    ("Dr. Pablo Santos", "dermatologia"),
    ("Dra. Elena Vidal", "dermatologia"),
    ("Dr. Javier Ortega", "medicina_general"),
    ("Dra. Nuria Campos", "medicina_general"),
    ("Dr. Sergio Prieto", "medicina_general"),
]


class ServicioCitas:
    def __init__(self):
        url = os.environ.get(
            "DATABASE_URL",
            "postgresql+psycopg://reservasalud:reservasalud@localhost:15432/reservasalud",
        )
        self.engine = create_engine(url)
        self.smtp_host = os.environ.get("SMTP_HOST", "localhost")
        self.smtp_port = int(os.environ.get("SMTP_PORT", "11025"))
        self.crear_tablas()

    def crear_tablas(self):
        with self.engine.begin() as conn:
            conn.execute(
                text(
                    "CREATE TABLE IF NOT EXISTS profesionales ("
                    " id SERIAL PRIMARY KEY, nombre TEXT NOT NULL,"
                    " especialidad TEXT NOT NULL)"
                )
            )
            conn.execute(
                text(
                    "CREATE TABLE IF NOT EXISTS citas ("
                    " id SERIAL PRIMARY KEY,"
                    " profesional_id INTEGER NOT NULL REFERENCES profesionales(id),"
                    " paciente TEXT NOT NULL, telefono TEXT NOT NULL,"
                    " especialidad TEXT NOT NULL, inicio TIMESTAMP NOT NULL,"
                    " fin TIMESTAMP NOT NULL, estado TEXT NOT NULL DEFAULT 'activa')"
                )
            )
            n = conn.execute(text("SELECT count(*) FROM profesionales")).scalar()
            if n == 0:
                for nombre, esp in PROFESIONALES:
                    conn.execute(
                        text("INSERT INTO profesionales (nombre, especialidad) VALUES (:n, :e)"),
                        {"n": nombre, "e": esp},
                    )

    def reservar(self, datos):
        esp = datos.get("especialidad")
        if esp not in DURACIONES:
            raise HTTPException(status_code=422, detail="Especialidad desconocida")
        if not datos.get("paciente") or not datos.get("telefono"):
            raise HTTPException(status_code=422, detail="Faltan datos del paciente")
        tel = datos["telefono"].replace(" ", "")
        if not tel.lstrip("+").isdigit() or len(tel.lstrip("+")) < 9:
            raise HTTPException(status_code=422, detail="Teléfono no válido")
        try:
            inicio = datetime.fromisoformat(datos.get("inicio", ""))
        except ValueError:
            raise HTTPException(status_code=422, detail="Fecha no válida")
        if inicio < datetime.now():
            raise HTTPException(status_code=422, detail="No se puede reservar en el pasado")
        if inicio.weekday() >= 5:
            raise HTTPException(status_code=422, detail="La consulta no abre en fin de semana")
        if inicio.minute % 15 != 0 or inicio.second != 0:
            raise HTTPException(status_code=422, detail="Las citas empiezan cada 15 minutos")
        if inicio.time() < time(8, 0) or inicio.time() > time(19, 30):
            raise HTTPException(status_code=422, detail="Fuera del horario de consulta")
        if esp == "cardiologia":
            fin = inicio + timedelta(minutes=45)
        else:
            fin = inicio + timedelta(minutes=30)

        with self.engine.begin() as conn:
            profs = conn.execute(
                text("SELECT id, nombre FROM profesionales WHERE especialidad = :e ORDER BY id"),
                {"e": esp},
            ).all()
            elegido = None
            for p in profs:
                ocupado = conn.execute(
                    text(
                        "SELECT count(*) FROM citas WHERE profesional_id = :p"
                        " AND inicio = :i AND estado = 'activa'"
                    ),
                    {"p": p.id, "i": inicio},
                ).scalar()
                if ocupado == 0:
                    elegido = p
                    break
            if elegido is None:
                raise HTTPException(status_code=409, detail="No hay profesionales libres")
            nuevo_id = conn.execute(
                text(
                    "INSERT INTO citas (profesional_id, paciente, telefono, especialidad,"
                    " inicio, fin) VALUES (:p, :pa, :t, :e, :i, :f) RETURNING id"
                ),
                {"p": elegido.id, "pa": datos["paciente"], "t": tel, "e": esp,
                 "i": inicio, "f": fin},
            ).scalar()

        # Aviso por SMS: la pasarela convierte cada correo en un SMS al número del destinatario
        msg = EmailMessage()
        msg["From"] = "avisos@reservasalud.test"
        msg["To"] = tel.lstrip("+") + "@sms.reservasalud.test"
        msg["Subject"] = "Cita confirmada"
        msg.set_content(
            "ReservaSalud: cita de " + esp + " el " + inicio.strftime("%d/%m/%Y")
            + " a las " + inicio.strftime("%H:%M") + " con " + elegido.nombre
            + ". Ref. " + str(nuevo_id)
        )
        s = smtplib.SMTP(self.smtp_host, self.smtp_port, timeout=10)
        s.send_message(msg)
        s.quit()

        return {
            "id": nuevo_id,
            "profesional": elegido.nombre,
            "especialidad": esp,
            "inicio": inicio.isoformat(),
            "fin": fin.isoformat(),
        }

    def cancelar(self, cita_id):
        with self.engine.begin() as conn:
            fila = conn.execute(
                text("SELECT id, telefono, especialidad, inicio, estado FROM citas WHERE id = :id"),
                {"id": cita_id},
            ).first()
            if fila is None:
                raise HTTPException(status_code=404, detail="La cita no existe")
            if fila.estado != "activa":
                raise HTTPException(status_code=409, detail="La cita ya estaba cancelada")
            if fila.inicio < datetime.now():
                raise HTTPException(status_code=409, detail="La cita ya ha pasado")
            if fila.inicio - datetime.now() < timedelta(hours=24):
                raise HTTPException(
                    status_code=409, detail="Solo se puede cancelar con 24 horas de antelación"
                )
            conn.execute(
                text("UPDATE citas SET estado = 'cancelada' WHERE id = :id"), {"id": cita_id}
            )

        msg = EmailMessage()
        msg["From"] = "avisos@reservasalud.test"
        msg["To"] = fila.telefono.lstrip("+") + "@sms.reservasalud.test"
        msg["Subject"] = "Cita cancelada"
        msg.set_content(
            "ReservaSalud: se ha cancelado su cita de " + fila.especialidad + " del "
            + fila.inicio.strftime("%d/%m/%Y") + " a las " + fila.inicio.strftime("%H:%M")
            + ". Ref. " + str(cita_id)
        )
        s = smtplib.SMTP(self.smtp_host, self.smtp_port, timeout=10)
        s.send_message(msg)
        s.quit()

    def historial(self, telefono):
        tel = telefono.replace(" ", "")
        with self.engine.connect() as conn:
            filas = conn.execute(
                text(
                    "SELECT id, profesional_id, especialidad, inicio, fin, estado FROM citas"
                    " WHERE telefono = :t ORDER BY inicio"
                ),
                {"t": tel},
            ).all()
            resultado = []
            for f in filas:
                nombre = conn.execute(
                    text("SELECT nombre FROM profesionales WHERE id = :id"),
                    {"id": f.profesional_id},
                ).scalar()
                resultado.append(
                    {
                        "id": f.id,
                        "profesional": nombre,
                        "especialidad": f.especialidad,
                        "inicio": f.inicio.isoformat(),
                        "fin": f.fin.isoformat(),
                        "estado": f.estado,
                    }
                )
        return resultado
