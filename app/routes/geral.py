from flask import Blueprint, jsonify

bp = Blueprint("geral", __name__)


@bp.route("/")
def index():
    return jsonify({"message": "App pronto para você começar as rotas"})


@bp.route("/sobre")
def sobre():
    return jsonify({"message": "Página sobre"})
