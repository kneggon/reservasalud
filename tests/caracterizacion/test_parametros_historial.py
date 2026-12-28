"""Contrato de persistencia del historial antes y después de extraer el adaptador."""

from importlib.util import find_spec
from unittest.mock import MagicMock, patch

from sqlalchemy import Engine


def _lector_historial(motor):
    if find_spec("citas_api.servicio_citas") is not None:
        from citas_api import servicio_citas

        # El constructor heredado intenta crear las tablas al arrancar.
        with (
            patch.object(servicio_citas, "create_engine", return_value=motor),
            patch.object(servicio_citas.ServicioCitas, "crear_tablas"),
        ):
            return servicio_citas.ServicioCitas()

    from citas_api.adaptadores.repositorio_sql import RepositorioCitasSQL

    return RepositorioCitasSQL(motor)


def test_historial_envia_el_telefono_como_parametro():
    motor = MagicMock(spec=Engine)
    conexion = motor.connect.return_value.__enter__.return_value
    conexion.execute.return_value.all.return_value = []
    lector = _lector_historial(motor)

    sentencias = []
    for telefono in ("+34600111222", "+34600333444"):
        conexion.execute.reset_mock()
        assert lector.historial(telefono) == []
        conexion.execute.assert_called_once()
        sentencia, parametros = conexion.execute.call_args.args
        compilada = sentencia.compile()
        assert parametros.keys() == compilada.params.keys()
        assert list(parametros.values()) == [telefono]
        assert telefono not in str(compilada)
        sentencias.append(str(compilada))

    assert sentencias[0] == sentencias[1]
