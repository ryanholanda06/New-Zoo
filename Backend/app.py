from flask import Flask, request, jsonify, session
from flask_cors import CORS
from conector import Database
from usuarios import identificar_usuario
from permissoes import exigir_perfil
from ingressos import comprar_ingresso, registrar_entrada
from consultas import SQL
from datetime import date, time, datetime
import secrets
from avaliacoes import registrar_avaliacao

MAX_INT = 2147483647

TIPOS_ATENDIMENTO = [
    "Consulta de rotina",
    "Retorno",
    "Vacinação",
    "Exame clínico"
]

STATUS_ATENDIMENTO = [
    "Agendado",
    "Realizado"
]


app = Flask(__name__)

app.secret_key = secrets.token_hex(32)

CORS(app, supports_credentials=True, origins=[
    "http://127.0.0.1:5500",
    "http://127.0.0.1:8000"
])

app.json.ensure_ascii = False

db = Database()


# LOGIN

@app.route('/login', methods=['POST'])
def login():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Dados inválidos"}), 400

    cpf = dados.get('cpf', '')
    senha = dados.get('senha', '')

    if not isinstance(cpf, str) or len(cpf) != 11 or not cpf.isdigit():
        return jsonify({"erro": "CPF inválido"}), 400

    usuario = identificar_usuario(cpf)

    if not usuario:
        return jsonify({
            "erro": "CPF ou senha inválidos"
        }), 401

    senhas = {
        "visitante": "visitante123",
        "biologo": "biologo123",
        "veterinario": "vet123",
        "funcionario": "func123"
    }

    perfil = usuario['perfil']

    if perfil not in senhas or senha != senhas[perfil]:
        return jsonify({
            "erro": "CPF ou senha inválidos"
        }), 401

    session.clear()

    session['cpf'] = usuario['cpf']
    session['perfil'] = perfil

    return jsonify({
        "mensagem": "Login realizado com sucesso",
        "usuario": usuario
    }), 200


# LOGOUT

@app.route('/logout', methods=['POST'])
def logout():

    session.clear()

    return jsonify({
        "mensagem": "Logout realizado com sucesso"
    }), 200


# USUÁRIO ATUAL

@app.route('/usuario', methods=['GET'])
@exigir_perfil('visitante', 'funcionario', 'biologo', 'veterinario')
def usuario_atual():

    usuario = identificar_usuario(session['cpf'])

    if not usuario:
        session.clear()
        return jsonify({"erro": "Usuário não encontrado"}), 401

    return jsonify(usuario), 200


# CONSULTA 1
# Quantidade de animais por espécie

@app.route('/animais-por-especie', methods=['GET'])
@exigir_perfil('funcionario', 'biologo', 'veterinario')
def animais_por_especie():

    resultado = db.execute_select(
        SQL["ANIMAIS_POR_ESPECIE"]
    )

    return jsonify(resultado), 200


# CONSULTA 2
# Ranking das atrações

@app.route('/ranking-atracoes', methods=['GET'])
@exigir_perfil('visitante', 'funcionario', 'biologo', 'veterinario')
def ranking_atracoes():

    resultado = db.execute_select(
        SQL["RANKING_ATRACOES"]
    )

    return jsonify(resultado), 200


# CONSULTA 3
# Ocupação dos recintos

@app.route('/ocupacao-recintos', methods=['GET'])
@exigir_perfil('funcionario', 'biologo', 'veterinario')
def ocupacao_recintos():

    resultado = db.execute_select(
        SQL["OCUPACAO_RECINTOS"]
    )

    return jsonify(resultado), 200


# CONSULTA 4
# Faturamento por tipo de ingresso

@app.route('/faturamento-por-tipo', methods=['GET'])
@exigir_perfil('funcionario', 'veterinario')
def faturamento_por_tipo():

    resultado = db.execute_select(
        SQL["FATURAMENTO_POR_TIPO"]
    )

    return jsonify(resultado), 200


# CONSULTA 4.1
# Faturamento total

@app.route('/faturamento-total', methods=['GET'])
@exigir_perfil('funcionario', 'veterinario')
def faturamento_total():

    resultado = db.execute_select(
        SQL["FATURAMENTO_TOTAL"]
    )

    return jsonify(resultado), 200


# CONSULTA 5
# Atendimentos por veterinário

@app.route('/atendimentos-por-veterinario', methods=['GET'])
@exigir_perfil('veterinario')
def atendimentos_por_veterinario():

    resultado = db.execute_select(
        SQL["ATENDIMENTOS_POR_VETERINARIO"]
    )

    return jsonify(resultado), 200


# CONSULTA 6
# Visitantes com mais de dois ingressos

@app.route('/visitantes-mais-ingressos', methods=['GET'])
@exigir_perfil('funcionario', 'veterinario')
def visitantes_mais_ingressos():

    resultado = db.execute_select(
        SQL["VISITANTES_MAIS_INGRESSOS"]
    )

    return jsonify(resultado), 200


# CONSULTA 7
# Faturamento mensal

@app.route('/faturamento-mensal', methods=['GET'])
@exigir_perfil('funcionario', 'veterinario')
def faturamento_mensal():

    resultado = db.execute_select(
        SQL["FATURAMENTO_MENSAL"]
    )

    return jsonify(resultado), 200


# CONSULTA 8
# Atrações bem avaliadas

@app.route('/atracoes-bem-avaliadas', methods=['GET'])
@exigir_perfil('visitante', 'funcionario', 'biologo', 'veterinario')
def atracoes_bem_avaliadas():

    resultado = db.execute_select(
        SQL["ATRACOES_BEM_AVALIADAS"]
    )

    return jsonify(resultado), 200


# CONSULTA 9
# Visitantes com gastos acima da média

@app.route('/visitantes-gastos-acima-media', methods=['GET'])
@exigir_perfil('funcionario', 'veterinario')
def visitantes_gastos_acima_media():

    resultado = db.execute_select(
        SQL["VISITANTES_GASTOS_ACIMA_MEDIA"]
    )

    return jsonify(resultado), 200


# CONSULTA 10
# Animais e respectivos recintos

@app.route('/animais-recintos', methods=['GET'])
@exigir_perfil('funcionario', 'biologo', 'veterinario')
def animais_recintos():

    resultado = db.execute_select(
        SQL["ANIMAIS_RECINTOS"]
    )

    return jsonify(resultado), 200


# CONSULTA 11
# Veterinários com atendimentos acima da média

@app.route('/veterinarios-acima-media', methods=['GET'])
@exigir_perfil('veterinario')
def veterinarios_acima_media():

    resultado = db.execute_select(
        SQL["VETERINARIOS_ACIMA_MEDIA"]
    )

    return jsonify(resultado), 200


# CONSULTA 12
# Recintos com pelo menos 50% de ocupação

@app.route('/recintos-ocupacao-50', methods=['GET'])
@exigir_perfil('funcionario', 'biologo', 'veterinario')
def recintos_ocupacao_50():

    resultado = db.execute_select(
        SQL["RECINTOS_OCUPACAO_50"]
    )

    return jsonify(resultado), 200


# CONSULTA 13
# Visitantes que nunca avaliaram uma atração

@app.route('/visitantes-sem-avaliacao', methods=['GET'])
@exigir_perfil('funcionario', 'veterinario')
def visitantes_sem_avaliacao():

    resultado = db.execute_select(
        SQL["VISITANTES_SEM_AVALIACAO"]
    )

    return jsonify(resultado), 200


# CONSULTA 14
# Fluxo de visitantes

@app.route('/fluxo-visitantes', methods=['GET'])
@exigir_perfil('funcionario', 'veterinario')
def fluxo_visitantes():

    resultado = db.execute_select(
        SQL["FLUXO_VISITANTES"]
    )

    return jsonify(resultado), 200


# CONSULTA 15
# Funcionários especializados

@app.route('/funcionarios-especializados', methods=['GET'])
@exigir_perfil('veterinario')
def funcionarios_especializados():

    resultado = db.execute_select(
        SQL["FUNCIONARIOS_ESPECIALIZADOS"]
    )

    return jsonify(resultado), 200


# CONSULTA 16
# Cronograma e vagas disponíveis

@app.route('/cronograma', methods=['GET'])
@exigir_perfil('visitante', 'funcionario', 'biologo', 'veterinario')
def cronograma():

    data = request.args.get('data') or None
    horario = request.args.get('horario') or None

    try:

        if data:
            data = date.fromisoformat(data)

        if horario:
            horario = time.fromisoformat(horario)

            if horario.tzinfo is not None:
                raise ValueError("Horário inválido")

    except ValueError:

        return jsonify({
            "erro": "Data ou horário inválido"
        }), 400

    params = {
        "data": data,
        "horario": horario
    }

    resultado = db.execute_select(
        SQL["CRONOGRAMA_VAGAS"],
        params
    )

    for item in resultado:

        item['data'] = str(item['data'])
        item['horario_inicio'] = str(item['horario_inicio'])
        item['horario_fim'] = str(item['horario_fim'])

        if session.get('perfil') == 'visitante':

            item.pop('ingressos_vendidos', None)
            item.pop('capacidade_maxima', None)

    return jsonify(resultado), 200


# COMPRA DE INGRESSOS E PACOTES

@app.route('/comprar-ingresso', methods=['POST'])
@exigir_perfil('visitante')
def realizar_compra():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Dados inválidos"}), 400

    cpf = session['cpf']
    tipo = dados.get('tipo')
    atividades = dados.get('atividades')

    if not isinstance(tipo, str):
        return jsonify({"erro": "Tipo inválido"}), 400

    try:

        ingresso = comprar_ingresso(
            cpf, tipo, atividades
        )

        return jsonify({
            "mensagem": "Compra realizada com sucesso",
            "ingresso": ingresso
        }), 201

    except ValueError as erro:

        return jsonify({
            "erro": str(erro)
        }), 400

    except Exception:

        app.logger.exception("Erro na compra")

        return jsonify({
            "erro": "Erro ao realizar a compra"
        }), 500

# CONSULTA 22
# Ingressos do visitante conectado

@app.route('/meus-ingressos', methods=['GET'])
@exigir_perfil('visitante')
def meus_ingressos():

    cpf = session['cpf']

    resultado = db.execute_select(
        SQL["MEUS_INGRESSOS"],
        (cpf,)
    )

    for item in resultado:

        campos = [
            'data_compra',
            'data_visita',
            'horario_inicio',
            'horario_fim',
            'data_hora_entrada'
        ]

        for campo in campos:
            if item[campo] is not None:
                item[campo] = str(item[campo])

    return jsonify(resultado), 200

# CONSULTA 23
# Listar atrações e notas médias

@app.route('/atracoes', methods=['GET'])
@exigir_perfil('visitante', 'funcionario', 'biologo', 'veterinario')
def listar_atracoes():

    resultado = db.execute_select(
        SQL["LISTAR_ATRACOES"]
    )

    return jsonify(resultado), 200


# CONSULTA 24
# Consultar avaliações das atrações

@app.route('/avaliacoes', methods=['GET'])
@exigir_perfil('visitante', 'funcionario', 'biologo', 'veterinario')
def consultar_avaliacoes():

    id_atracao = request.args.get('id_atracao')

    if id_atracao is not None:

        try:
            id_atracao = int(id_atracao)

            if not 1 <= id_atracao <= MAX_INT:
                raise ValueError()

        except ValueError:
            return jsonify({
                "erro": "Atração inválida"
            }), 400

    resultado = db.execute_select(
        SQL["CONSULTAR_AVALIACOES"],
        {"id_atracao": id_atracao}
    )

    for item in resultado:
        item['data_hora'] = str(item['data_hora'])

    return jsonify(resultado), 200


# CONSULTA 25
# Registrar uma avaliação

@app.route('/avaliar-atracao', methods=['POST'])
@exigir_perfil('visitante')
def avaliar_atracao():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Dados inválidos"}), 400

    cpf = session['cpf']

    id_atracao = dados.get('id_atracao')
    nota = dados.get('nota')
    comentario = dados.get('comentario', '')

    if type(id_atracao) is not int or not 1 <= id_atracao <= MAX_INT:
        return jsonify({"erro": "Atração inválida"}), 400

    if type(nota) is not int or nota < 1 or nota > 5:
        return jsonify({
            "erro": "A nota deve estar entre 1 e 5"
        }), 400

    if not isinstance(comentario, str) or len(comentario) > 500:
        return jsonify({
            "erro": "Comentário inválido"
        }), 400

    try:

        avaliacao = registrar_avaliacao(
            cpf,
            id_atracao,
            nota,
            comentario.strip()
        )

        return jsonify({
            "mensagem": "Avaliação registrada com sucesso",
            "avaliacao": avaliacao
        }), 201

    except ValueError as erro:

        return jsonify({
            "erro": str(erro)
        }), 400

    except Exception:

        app.logger.exception("Erro na avaliação")

        return jsonify({
            "erro": "Erro ao registrar avaliação"
        }), 500

# CONSULTA 26
# Rotina dos animais

@app.route('/rotina-animais', methods=['GET'])
@exigir_perfil('funcionario', 'biologo', 'veterinario')
def rotina_animais():

    resultado = db.execute_select(
        SQL["ROTINA_ANIMAIS"]
    )

    return jsonify(resultado), 200


# CONSULTA 27
# Rotina dos recintos

@app.route('/rotina-recintos', methods=['GET'])
@exigir_perfil('funcionario', 'biologo', 'veterinario')
def rotina_recintos():

    resultado = db.execute_select(
        SQL["ROTINA_RECINTOS"]
    )

    return jsonify(resultado), 200

# Função auxiliar para atualizar rotinas

def atualizar_rotina(consulta, campo_id, mensagem):

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Dados inválidos"}), 400

    identificador = dados.get(campo_id)

    if type(identificador) is not int or not 1 <= identificador <= MAX_INT:
        return jsonify({"erro": "Identificador inválido"}), 400

    try:

        resultado = db.execute_returning(
            SQL[consulta],
            (identificador,)
        )

        if not resultado:
            return jsonify({
                "erro": "Registro não encontrado"
            }), 404

        return jsonify({
            "mensagem": mensagem,
            "registro": resultado
        }), 200

    except Exception:

        app.logger.exception("Erro ao atualizar rotina")

        return jsonify({
            "erro": "Erro ao atualizar rotina"
        }), 500


# CONSULTA 28
# Registrar alimentação

@app.route('/registrar-alimentacao', methods=['POST'])
@exigir_perfil('funcionario', 'biologo', 'veterinario')
def registrar_alimentacao():

    return atualizar_rotina(
        "REGISTRAR_ALIMENTACAO",
        "id_animal",
        "Alimentação registrada com sucesso"
    )


# CONSULTA 29
# Registrar limpeza

@app.route('/registrar-limpeza', methods=['POST'])
@exigir_perfil('funcionario', 'biologo', 'veterinario')
def registrar_limpeza():

    return atualizar_rotina(
        "REGISTRAR_LIMPEZA",
        "id_recinto",
        "Limpeza registrada com sucesso"
    )


# CONSULTA 30
# Registrar manutenção

@app.route('/registrar-manutencao', methods=['POST'])
@exigir_perfil('funcionario', 'biologo', 'veterinario')
def registrar_manutencao():

    return atualizar_rotina(
        "REGISTRAR_MANUTENCAO",
        "id_recinto",
        "Manutenção registrada com sucesso"
    )

# Função auxiliar para validar os filtros dos relatórios

def filtros_relatorio():

    data_inicio = request.args.get('data_inicio') or None
    data_fim = request.args.get('data_fim') or None
    tipo = request.args.get('tipo') or None
    dia_semana = request.args.get('dia_semana') or None
    id_atracao = request.args.get('id_atracao') or None

    if data_inicio:
        data_inicio = date.fromisoformat(data_inicio)

    if data_fim:
        data_fim = date.fromisoformat(data_fim)

    if data_inicio and data_fim:
        if data_inicio > data_fim:
            raise ValueError(
                "A data inicial não pode ser posterior à final"
            )

    if tipo and tipo not in ["Inteira", "Meia"]:
        raise ValueError("Tipo de ingresso inválido")

    if dia_semana:
        dia_semana = int(dia_semana)

        if not 1 <= dia_semana <= 7:
            raise ValueError("Dia da semana inválido")

    if id_atracao:
        id_atracao = int(id_atracao)

        if not 1 <= id_atracao <= MAX_INT:
            raise ValueError("Atração inválida")

    return {
        "data_inicio": data_inicio,
        "data_fim": data_fim,
        "tipo": tipo,
        "dia_semana": dia_semana,
        "id_atracao": id_atracao
    }


# Função auxiliar para executar os relatórios

def executar_relatorio(consulta):

    try:

        params = filtros_relatorio()

    except ValueError as erro:

        return jsonify({
            "erro": str(erro)
        }), 400

    try:

        resultado = db.execute_select(
            SQL[consulta],
            params
        )

        return jsonify(resultado), 200

    except Exception:

        app.logger.exception("Erro ao consultar relatório")

        return jsonify({
            "erro": "Erro ao consultar relatório"
        }), 500


# CONSULTA 31
# Capacidade das atrações

@app.route('/capacidade-atracoes', methods=['GET'])
@exigir_perfil('funcionario', 'biologo', 'veterinario')
def capacidade_atracoes():

    return executar_relatorio(
        "CAPACIDADE_ATRACOES"
    )


# CONSULTA 32
# Relatório de fluxo de visitantes

@app.route('/relatorio-fluxo', methods=['GET'])
@exigir_perfil('funcionario', 'veterinario')
def relatorio_fluxo():

    return executar_relatorio(
        "RELATORIO_FLUXO"
    )


# CONSULTA 33
# Relatório de vendas de ingressos

@app.route('/relatorio-vendas', methods=['GET'])
@exigir_perfil('funcionario', 'veterinario')
def relatorio_vendas():

    return executar_relatorio(
        "RELATORIO_VENDAS"
    )

# CONSULTA 34
# Dietas por espécie e recinto

@app.route('/dietas', methods=['GET'])
@exigir_perfil('funcionario', 'biologo', 'veterinario')
def consultar_dietas():

    id_especie = request.args.get('id_especie') or None
    id_recinto = request.args.get('id_recinto') or None

    try:

        if id_especie is not None:
            id_especie = int(id_especie)

            if not 1 <= id_especie <= MAX_INT:
                raise ValueError()

        if id_recinto is not None:
            id_recinto = int(id_recinto)

            if not 1 <= id_recinto <= MAX_INT:
                raise ValueError()

    except ValueError:

        return jsonify({
            "erro": "Espécie ou recinto inválido"
        }), 400

    params = {
        "id_especie": id_especie,
        "id_recinto": id_recinto
    }

    resultado = db.execute_select(
        SQL["DIETAS_ESPECIES_RECINTOS"],
        params
    )

    return jsonify(resultado), 200


# CONSULTA 35
# Carga de trabalho dos funcionários

@app.route('/carga-funcionarios', methods=['GET'])
@exigir_perfil('veterinario')
def carga_funcionarios():

    resultado = db.execute_select(
        SQL["CARGA_FUNCIONARIOS"]
    )

    return jsonify(resultado), 200

# CONSULTA 36
# Consultar atendimentos veterinários

@app.route('/atendimentos', methods=['GET'])
@exigir_perfil('veterinario')
def consultar_atendimentos():

    id_animal = request.args.get('id_animal') or None
    tipo = request.args.get('tipo') or None
    status = request.args.get('status') or None

    try:

        if id_animal is not None:
            id_animal = int(id_animal)

            if not 1 <= id_animal <= MAX_INT:
                raise ValueError("Animal inválido")

        if tipo and tipo not in TIPOS_ATENDIMENTO:
            raise ValueError("Tipo de atendimento inválido")

        if status and status not in STATUS_ATENDIMENTO:
            raise ValueError("Status inválido")

    except ValueError as erro:

        return jsonify({"erro": str(erro)}), 400

    params = {
        "id_animal": id_animal,
        "tipo": tipo,
        "status": status
    }

    resultado = db.execute_select(
        SQL["CONSULTAR_ATENDIMENTOS"],
        params
    )

    return jsonify(resultado), 200


# CONSULTA 37
# Agendar atendimento veterinário

@app.route('/agendar-atendimento', methods=['POST'])
@exigir_perfil('veterinario')
def agendar_atendimento():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Dados inválidos"}), 400

    id_animal = dados.get('id_animal')
    tipo = dados.get('tipo')
    data_agendada = dados.get('data_agendada')

    if type(id_animal) is not int or not 1 <= id_animal <= MAX_INT:
        return jsonify({"erro": "Animal inválido"}), 400

    if tipo not in TIPOS_ATENDIMENTO:
        return jsonify({
            "erro": "Tipo de atendimento inválido"
        }), 400

    try:

        data_agendada = datetime.fromisoformat(data_agendada)

        if data_agendada.tzinfo is not None:
            raise ValueError()

    except (ValueError, TypeError):

        return jsonify({
            "erro": "Data e horário inválidos"
        }), 400

    params = {
        "id_animal": id_animal,
        "tipo": tipo,
        "data_agendada": data_agendada,
        "cpf": session['cpf']
    }

    try:

        resultado = db.execute_returning(
            SQL["AGENDAR_ATENDIMENTO"],
            params
        )

        if not resultado:
            return jsonify({
                "erro": "Animal inexistente ou data inválida"
            }), 400

        return jsonify({
            "mensagem": "Atendimento agendado com sucesso",
            "atendimento": resultado
        }), 201

    except Exception:

        app.logger.exception("Erro no agendamento")

        return jsonify({
            "erro": "Erro ao agendar atendimento"
        }), 500


# CONSULTA 38
# Concluir atendimento veterinário

@app.route('/concluir-atendimento', methods=['POST'])
@exigir_perfil('veterinario')
def concluir_atendimento():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Dados inválidos"}), 400

    id_atendimento = dados.get('id_atendimento')
    doenca = dados.get('doenca_diagnosticada')
    tratamento = dados.get('tratamento')

    if type(id_atendimento) is not int or not 1 <= id_atendimento <= MAX_INT:
        return jsonify({
            "erro": "Atendimento inválido"
        }), 400

    if doenca is not None:

        if not isinstance(doenca, str) or len(doenca) > 150 or "\x00" in doenca:
            return jsonify({"erro": "Diagnóstico inválido"}), 400

        doenca = doenca.strip() or None

    if tratamento is not None:

        if not isinstance(tratamento, str) or len(tratamento) > 255 or "\x00" in tratamento:
            return jsonify({"erro": "Tratamento inválido"}), 400

        tratamento = tratamento.strip() or None

    params = {
        "id_atendimento": id_atendimento,
        "doenca": doenca,
        "tratamento": tratamento,
        "cpf": session['cpf']
    }

    try:

        resultado = db.execute_returning(
            SQL["CONCLUIR_ATENDIMENTO"],
            params
        )

        if not resultado:
            return jsonify({
                "erro": "Atendimento indisponível para conclusão"
            }), 400

        return jsonify({
            "mensagem": "Atendimento concluído com sucesso",
            "atendimento": resultado
        }), 200

    except Exception:

        app.logger.exception("Erro ao concluir atendimento")

        return jsonify({
            "erro": "Erro ao concluir atendimento"
        }), 500


# CONSULTA 39
# Relatório de doenças e tratamentos

@app.route('/relatorio-doencas', methods=['GET'])
@exigir_perfil('veterinario')
def relatorio_doencas():

    resultado = db.execute_select(
        SQL["RELATORIO_DOENCAS"]
    )

    return jsonify(resultado), 200

# Função auxiliar para validar os dados da dieta

def validar_dieta(dados):

    campos = {
        "descricao": 255,
        "tipo_alimento": 100,
        "frequencia": 50,
        "porcao": 50
    }

    params = {}

    for campo in campos:

        valor = dados.get(campo)

        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"Campo inválido: {campo}")

        if "\x00" in valor:
            raise ValueError(f"Campo inválido: {campo}")

        if len(valor.strip()) > campos[campo]:
            raise ValueError(f"Campo {campo} excede {campos[campo]} caracteres")

        params[campo] = valor.strip()

    try:

        horario = time.fromisoformat(dados.get('horario'))

        if horario.tzinfo is not None:
            raise ValueError()

    except (ValueError, TypeError):

        raise ValueError("Horário inválido")

    params["horario"] = horario

    return params


# CONSULTA 40
# Cadastrar uma dieta

@app.route('/cadastrar-dieta', methods=['POST'])
@exigir_perfil('veterinario', 'biologo')
def cadastrar_dieta():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Dados inválidos"}), 400

    id_especie = dados.get('id_especie')

    if type(id_especie) is not int or not 1 <= id_especie <= MAX_INT:
        return jsonify({"erro": "Espécie inválida"}), 400

    try:

        params = validar_dieta(dados)
        params["id_especie"] = id_especie

        resultado = db.execute_returning(
            SQL["CADASTRAR_DIETA"],
            params
        )

        if not resultado:
            return jsonify({"erro": "Espécie não encontrada"}), 404

        return jsonify({
            "mensagem": "Dieta cadastrada com sucesso",
            "dieta": resultado
        }), 201

    except ValueError as erro:

        return jsonify({"erro": str(erro)}), 400

    except Exception:

        app.logger.exception("Erro ao cadastrar dieta")

        return jsonify({
            "erro": "Erro ao cadastrar dieta"
        }), 500


# CONSULTA 41
# Alterar uma dieta

@app.route('/alterar-dieta', methods=['PUT'])
@exigir_perfil('veterinario', 'biologo')
def alterar_dieta():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Dados inválidos"}), 400

    id_dieta = dados.get('id_dieta')

    if type(id_dieta) is not int or not 1 <= id_dieta <= MAX_INT:
        return jsonify({"erro": "Dieta inválida"}), 400

    try:

        params = validar_dieta(dados)
        params["id_dieta"] = id_dieta

        resultado = db.execute_returning(
            SQL["ALTERAR_DIETA"],
            params
        )

        if not resultado:
            return jsonify({"erro": "Dieta não encontrada"}), 404

        return jsonify({
            "mensagem": "Dieta alterada com sucesso",
            "dieta": resultado
        }), 200

    except ValueError as erro:

        return jsonify({"erro": str(erro)}), 400

    except Exception:

        app.logger.exception("Erro ao alterar dieta")

        return jsonify({
            "erro": "Erro ao alterar dieta"
        }), 500


# CONSULTA 42
# Listar espécies

@app.route('/especies', methods=['GET'])
@exigir_perfil('funcionario', 'biologo', 'veterinario')
def listar_especies():

    resultado = db.execute_select(
        SQL["LISTAR_ESPECIES"]
    )

    return jsonify(resultado), 200

# Função auxiliar para gerenciar alocações

def gerenciar_alocacao(consulta, mensagem, insercao):

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Dados inválidos"}), 400

    cpf = dados.get('cpf')
    id_recinto = dados.get('id_recinto')

    if not isinstance(cpf, str) or len(cpf) != 11 or not cpf.isdigit():
        return jsonify({"erro": "CPF inválido"}), 400

    if type(id_recinto) is not int or not 1 <= id_recinto <= MAX_INT:
        return jsonify({"erro": "Recinto inválido"}), 400

    params = {
        "cpf": cpf,
        "id_recinto": id_recinto
    }

    try:

        resultado = db.execute_returning(
            SQL[consulta],
            params
        )

        if not resultado:

            if insercao:
                return jsonify({
                    "erro": "Dados inexistentes, perfil incompatível ou associação já cadastrada"
                }), 400

            return jsonify({
                "erro": "Associação não encontrada"
            }), 404

        return jsonify({
            "mensagem": mensagem,
            "registro": resultado
        }), 201 if insercao else 200

    except Exception:

        app.logger.exception("Erro ao gerenciar alocação")

        return jsonify({
            "erro": "Erro ao gerenciar alocação"
        }), 500


# CONSULTA 43

@app.route('/alocacoes', methods=['GET'])
@exigir_perfil('veterinario')
def consultar_alocacoes():

    resultado = db.execute_select(
        SQL["CONSULTAR_ALOCACOES"]
    )

    return jsonify(resultado), 200


# CONSULTA 44

@app.route('/alocar-funcionario', methods=['POST'])
@exigir_perfil('veterinario')
def alocar_funcionario():

    return gerenciar_alocacao(
        "ALOCAR_FUNCIONARIO",
        "Funcionário alocado com sucesso",
        True
    )


# CONSULTA 45

@app.route('/alocar-biologo', methods=['POST'])
@exigir_perfil('veterinario')
def alocar_biologo():

    return gerenciar_alocacao(
        "ALOCAR_BIOLOGO",
        "Supervisão cadastrada com sucesso",
        True
    )


# CONSULTA 46

@app.route('/remover-alocacao', methods=['DELETE'])
@exigir_perfil('veterinario')
def remover_alocacao():

    return gerenciar_alocacao(
        "REMOVER_ALOCACAO",
        "Alocação removida com sucesso",
        False
    )


# CONSULTA 47

@app.route('/remover-supervisao', methods=['DELETE'])
@exigir_perfil('veterinario')
def remover_supervisao():

    return gerenciar_alocacao(
        "REMOVER_SUPERVISAO",
        "Supervisão removida com sucesso",
        False
    )

# CONSULTA 48
# Consultar acessos dos visitantes

@app.route('/acessos', methods=['GET'])
@exigir_perfil('funcionario', 'veterinario')
def consultar_acessos():

    id_ingresso = request.args.get('id_ingresso') or None
    data = request.args.get('data') or None

    try:

        if id_ingresso is not None:

            id_ingresso = int(id_ingresso)

            if not 1 <= id_ingresso <= MAX_INT:
                raise ValueError()

        if data is not None:
            data = date.fromisoformat(data)

    except ValueError:

        return jsonify({
            "erro": "Ingresso ou data inválidos"
        }), 400

    params = {
        "id_ingresso": id_ingresso,
        "data": data
    }

    resultado = db.execute_select(
        SQL["CONSULTAR_ACESSOS"],
        params
    )

    return jsonify(resultado), 200


# CONSULTAS 49, 50 e 51
# Registrar entrada em uma atividade

@app.route('/registrar-entrada', methods=['POST'])
@exigir_perfil('funcionario', 'veterinario')
def realizar_entrada():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Dados inválidos"}), 400

    id_ingresso = dados.get('id_ingresso')
    id_atividade = dados.get('id_atividade')

    if type(id_ingresso) is not int or not 1 <= id_ingresso <= MAX_INT:
        return jsonify({"erro": "Ingresso inválido"}), 400

    if type(id_atividade) is not int or not 1 <= id_atividade <= MAX_INT:
        return jsonify({"erro": "Atividade inválida"}), 400

    try:

        resultado = registrar_entrada(
            id_ingresso,
            id_atividade
        )

        return jsonify({
            "mensagem": "Entrada registrada com sucesso",
            "resultado": resultado
        }), 200

    except ValueError as erro:

        return jsonify({"erro": str(erro)}), 400

    except Exception:

        app.logger.exception("Erro ao registrar entrada")

        return jsonify({
            "erro": "Erro ao registrar entrada"
        }), 500

# INICIALIZAÇÃO DO SERVIDOR

if __name__ == '__main__':
    app.run(debug=True, port=5000)

