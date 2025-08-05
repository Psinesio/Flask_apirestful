from app_sql import Atividades, Pessoas, usuarios
from flask import Flask, request
from flask_httpauth import HTTPBasicAuth
from flask_restful import Api, Resource

auth = HTTPBasicAuth()
app = Flask(__name__)
api = Api(app)

# User authentication
# usuarios = {"admin": "321", "user": "abc"}

# @auth.verify_password
# def verify_password(username, password):
# print("Verificando usuário: ", username)
# print(usuarios.get(username) == password)
# if not (username, password):
#    return False
# return usuarios.get(username) == password


@auth.verify_password
def verify_password(username, password):
    print("Verificando usuário: ", username)
    print(usuarios.get(username) == password)
    if not (username, password):
        return False
    return usuarios.query.filter_by(username=username, password=password).first()


class PessoaResource(Resource):
    @auth.login_required
    def get(self, nome):
        pessoa = Pessoas.query.filter_by(nome=nome).first()
        try:
            response = {"id": pessoa.id, "nome": pessoa.nome, "idade": pessoa.idade}

        except AttributeError:
            response = {"message": "Pessoa não encontrada"}

        return response

    def put(self, nome):
        pessoa = Pessoas.query.filter_by(nome=nome).first()
        dados = request.json
        if "nome" in dados:
            pessoa.nome = dados["nome"]

        if "idade" in dados:
            pessoa.idade = dados["idade"]
        pessoa.save()
        response = {"id": pessoa.id, "nome": pessoa.nome, "idade": pessoa.idade}

        return response

    def delete(self, nome):
        pessoa = Pessoas.query.filter_by(nome=nome).first()
        mensagem = "Pessoa {} excluida com sucesso".format(pessoa.nome)
        pessoa.delete()

        return {"message": mensagem}


class PessoasList(Resource):
    @auth.login_required
    def get(self):
        pessoas = Pessoas.query.all()
        response = [{"id": i.id, "nome": i.nome, "idade": i.idade} for i in pessoas]
        return response

    def post(self):
        dados = request.json
        pessoa = Pessoas(nome=dados["nome"], idade=dados["idade"])
        pessoa.save()
        response = {"id": pessoa.id, "nome": pessoa.nome, "idade": pessoa.idade}
        return response


class ListaAtividades(Resource):
    @auth.login_required
    def get(self):
        atividades = Atividades.query.all()
        response = [
            {"id": i.id, "nome": i.nome, "pessoa": i.pessoa.nome} for i in atividades
        ]
        return response

    def post(self):
        dados = request.json
        pessoa = Pessoas.query.filter_by(nome=dados["pessoa"]).first()
        atividade = Atividades(nome=dados["nome"], pessoa=pessoa)
        response = {
            "id": atividade.id,
            "nome": atividade.nome,
            "pessoa": atividade.pessoa.nome,
        }


api.add_resource(PessoaResource, "/pessoas/<string:nome>/")
api.add_resource(PessoasList, "/pessoas/")
api.add_resource(ListaAtividades, "/atividades/")


if __name__ == "__main__":
    app.run(debug=True)
