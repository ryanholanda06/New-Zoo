from conector import Database
from consultas import SQL
from psycopg2.extras import RealDictCursor

db = Database()


def registrar_avaliacao(cpf, id_atracao, nota, comentario):

    params = {
        "cpf": cpf,
        "id_atracao": id_atracao,
        "nota": nota,
        "comentario": comentario
    }

    conn = db.get_connection()
    cursor = None

    try:

        cursor = conn.cursor(cursor_factory=RealDictCursor)

        cursor.execute(
            SQL["REGISTRAR_AVALIACAO"],
            params
        )

        avaliacao = cursor.fetchone()

        if not avaliacao:
            raise ValueError(
                "Você precisa participar da atração antes de avaliá-la"
            )

        conn.commit()

        avaliacao['data_hora'] = str(avaliacao['data_hora'])

        return dict(avaliacao)

    except Exception:

        conn.rollback()
        raise

    finally:

        try:
            if cursor is not None:
                cursor.close()
        finally:
            conn.close()