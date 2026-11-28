from conector import Database
from psycopg2.extras import RealDictCursor
from consultas import SQL

db = Database()
MAX_INT = 2147483647


def comprar_ingresso(cpf, tipo, atividades):

    precos = {
        "Inteira": 40,
        "Meia": 20
    }

    if tipo not in precos:
        raise ValueError("Tipo de ingresso inválido")

    if not isinstance(atividades, list) or not atividades:
        raise ValueError("Selecione pelo menos uma atividade")

    if any(type(a) is not int or not 1 <= a <= MAX_INT for a in atividades):
        raise ValueError("Atividades inválidas")

    if len(atividades) != len(set(atividades)):
        raise ValueError("Atividades repetidas")

    preco = precos[tipo]

    conn = db.get_connection()
    cursor = None

    try:

        cursor = conn.cursor(cursor_factory=RealDictCursor)

        datas = set()
        horarios = []

        for id_atividade in sorted(atividades):

            # Recupera e bloqueia a atividade

            cursor.execute(
                SQL["BLOQUEAR_ATIVIDADE"],
                (id_atividade,)
            )

            atividade = cursor.fetchone()

            if not atividade:
                raise ValueError("Atividade indisponível")

            # Recupera a quantidade de ingressos vendidos

            cursor.execute(
                SQL["CONTAR_INGRESSOS_VENDIDOS"],
                (id_atividade,)
            )

            vendidos = cursor.fetchone()['quantidade']

            if vendidos >= atividade['capacidade_maxima']:
                raise ValueError("Atividade sem vagas")

            datas.add(atividade['data'])

            horarios.append((
                atividade['horario_inicio'],
                atividade['horario_fim']
            ))

        # Verifica se todas as atividades ocorrem no mesmo dia

        if len(datas) != 1:
            raise ValueError(
                "As atividades devem ocorrer no mesmo dia"
            )

        # Verifica conflitos de horários

        horarios.sort()

        for i in range(1, len(horarios)):

            if horarios[i][0] < horarios[i - 1][1]:
                raise ValueError("Horários conflitantes")

        data_visita = next(iter(datas))

        # Registra o ingresso

        cursor.execute(
            SQL["INSERIR_INGRESSO"],
            (preco, tipo, data_visita, cpf)
        )

        id_ingresso = cursor.fetchone()['id_ingresso']

        # Associa o ingresso às atividades

        for id_atividade in atividades:

            cursor.execute(
                SQL["ASSOCIAR_INGRESSO_ATIVIDADE"],
                (id_ingresso, id_atividade)
            )

        conn.commit()

        return {
            "id_ingresso": id_ingresso,
            "tipo": tipo,
            "preco": preco,
            "data_visita": str(data_visita),
            "atividades": atividades
        }

    except Exception:

        conn.rollback()
        raise

    finally:

        try:
            if cursor is not None:
                cursor.close()
        finally:
            conn.close()


def registrar_entrada(id_ingresso, id_atividade):

    conn = db.get_connection()
    cursor = None

    try:

        cursor = conn.cursor(cursor_factory=RealDictCursor)

        cursor.execute(
            SQL["BLOQUEAR_INGRESSO"],
            (id_ingresso,)
        )

        if not cursor.fetchone():
            raise ValueError("Ingresso inexistente ou não pago")

        params = {
            "id_ingresso": id_ingresso,
            "id_atividade": id_atividade
        }

        cursor.execute(
            SQL["REGISTRAR_ENTRADA"],
            params
        )

        entrada = cursor.fetchone()

        if not entrada:
            raise ValueError(
                "Acesso inválido, já registrado ou fora do horário"
            )

        cursor.execute(
            SQL["ATUALIZAR_STATUS_INGRESSO"],
            (id_ingresso,)
        )

        status = cursor.fetchone()

        conn.commit()

        return {
            "entrada": dict(entrada),
            "ingresso_utilizado": status is not None
        }

    except Exception:

        conn.rollback()
        raise

    finally:

        try:
            if cursor is not None:
                cursor.close()
        finally:
            conn.close()