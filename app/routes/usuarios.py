from flask import Blueprint, jsonify

bp = Blueprint("usuarios", __name__, url_prefix="/usuarios")


@bp.route("", methods=["GET"])
def listar_usuarios():
    return jsonify({"message": "Listar usuários"})

@bp.route("/<int:id>", methods=["GET"])
def detalhe_usuario(id):
    return jsonify({"message": f"Detalhes do usuário {id}"})
