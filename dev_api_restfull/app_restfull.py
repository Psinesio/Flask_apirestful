import json

from flask import Flask, request
from flask_restful import Api, Resource
from habilidades import Habilidades

app = Flask(__name__)
api = Api(app)

desenvolvedores = [
    {"id": "0", "nome": "Alice", "habilidades": ["Python", "Flask"]},
    {"id": "1", "nome": "Bob", "habilidades": ["JavaScript", "React"]},
    {"id": "2", "nome": "Charlie", "habilidades": ["Java", "Spring"]},
    {"id": "3", "nome": "Diana", "habilidades": ["C#", ".NET"]},
    {"id": "4", "nome": "Eve", "habilidades": ["Go", "Kubernetes"]},
]


# Devolve um desenvolvedor pelo ID, tambem altera e remove
class desenvolvedor(Resource):
    def get(self, id):
        try:
            response = desenvolvedores[id]
        except IndexError:
            mensagem = "Desenvolvedor de ID {} não encontrado".format(id)
            response = {"status": "error", "message": mensagem}
        except Exception:
            mensagem = "Erro ao buscar desenvolvedor de ID {}".format(id)
            response = {"status": "error", "message": mensagem}
        return response

    def put(self, id):
        dados = json.loads(request.data)
        desenvolvedores[id] = dados
        return dados

    def delete(self, id):
        desenvolvedores.pop(id)
        return {"status": "success", "message": "Desenvolvedor removido"}


# Lista todos os desenvolvedores e permite adicionar novos
class lista_desenvolvedores(Resource):
    def get(self):
        return desenvolvedores

    def post(self):
        dados = json.loads(request.data)
        posicao = len(desenvolvedores)
        dados["id"] = str(posicao)
        desenvolvedores.append(dados)
        return {
            "status": "success",
            "message": "Desenvolvedor adicionado",
            "dev": dados,
        }, 201


api.add_resource(desenvolvedor, "/dev/<int:id>/")
api.add_resource(lista_desenvolvedores, "/dev/")
api.add_resource(Habilidades, "/habilidades/")

if __name__ == "__main__":
    app.run(debug=True)
