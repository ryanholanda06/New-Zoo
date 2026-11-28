from pathlib import Path


def carregar_consultas():

    caminho = Path(__file__).parent / "consultas_zoologico.sql"

    consultas = {}
    nome = None

    with open(caminho, "r", encoding="utf-8") as arquivo:

        for linha in arquivo:

            if linha.startswith("-- NOME:"):

                nome = linha.split(":", 1)[1].strip()

                if nome in consultas:
                    raise ValueError(f"Consulta duplicada: {nome}")

                consultas[nome] = ""

            elif nome is not None:

                consultas[nome] += linha

    return consultas


SQL = carregar_consultas()