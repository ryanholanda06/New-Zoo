from flask import session, jsonify
from functools import wraps


def exigir_perfil(*perfis_permitidos):

    def decorator(funcao):

        @wraps(funcao)
        def verificar(*args, **kwargs):

            if 'cpf' not in session:
                return jsonify({
                    "erro": "Usuário não autenticado"
                }), 401

            perfil = session.get('perfil')

            if perfil not in perfis_permitidos:
                return jsonify({
                    "erro": "Acesso não permitido"
                }), 403

            return funcao(*args, **kwargs)

        return verificar

    return decorator