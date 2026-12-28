"""Muestra estática para el control de Semgrep. No se conecta a ninguna base de datos."""

from sqlalchemy import text


def sentencia_de_ejemplo():
    """Construye una expresión fija sin entradas externas ni ejecución de SQL."""
    return text(f"SELECT {1}")
