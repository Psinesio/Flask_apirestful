import json

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/<id>")
def pessoa(id):
    return jsonify({"id": id, "nome": "João", "idade": 30, "cidade": "São Paulo"})


@app.route("/soma", methods=["POST"])
def soma():
    dados = json.loads(request.data)
    total = sum(dados["valores"])

    return {"soma": total}


if __name__ == "__main__":
    app.run(debug=True)
