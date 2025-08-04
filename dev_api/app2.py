import json

from flask import Flask, jsonify, request

app = Flask(__name__)
desenvolvedores = [
    {"id": "0", "nome": "Alice", "habilidades": ["Python", "Flask"]},
    {"id": "1", "nome": "Bob", "habilidades": ["JavaScript", "React"]},
    {"id": "2", "nome": "Charlie", "habilidades": ["Java", "Spring"]},
    {"id": "3", "nome": "Diana", "habilidades": ["C#", ".NET"]},
    {"id": "4", "nome": "Eve", "habilidades": ["Go", "Kubernetes"]},
]


# Devolve um desenvolvedor pelo ID, tambem altera e remove
@app.route("/dev/<int:id>/", methods=["GET", "PUT", "DELETE"])
def desenvolvedor(id):
    if request.method == "GET":
        try:
            response = desenvolvedores[id]
        except IndexError:
            mensagem = "Desenvolvedor de ID {} não encontrado".format(id)
            response = {"status": "error", "message": mensagem}
        except Exception:
            mensagem = "Erro ao buscar desenvolvedor de ID {}".format(id)
            response = {"status": "error", "message": mensagem}
        return jsonify(response)

    elif request.method == "PUT":
        dados = json.loads(request.data)
        desenvolvedores[id] = dados
        return jsonify(dados)
    elif request.method == "DELETE":
        desenvolvedores.pop(id)
        return jsonify({"status": "success", "message": "Desenvolvedor removido"})


# Lista todos os desenvolvedores e permite adicionar novos
@app.route("/dev/", methods=["GET", "POST"])
def lista_desenvolvedores():
    if request.method == "GET":
        return jsonify(desenvolvedores)
    elif request.method == "POST":
        dados = json.loads(request.data)
        posicao = len(desenvolvedores)
        dados["id"] = posicao
        desenvolvedores.append(dados)
        return jsonify(desenvolvedores[posicao])


if __name__ == "__main__":
    app.run(debug=True)
