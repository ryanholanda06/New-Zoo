from conector import Database
from consultas import SQL

db = Database()


def identificar_usuario(cpf):

    resultado = db.execute_select(
        SQL["IDENTIFICAR_USUARIO"],
        (cpf,)
    )

    if resultado:
        return dict(resultado[0])

    return None