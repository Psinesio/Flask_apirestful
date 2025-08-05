from app_sql import Pessoas, db_session, usuarios


# This script demonstrates basic CRUD operations using SQLAlchemy with a SQLite database.
def insere_pessoas():
    pessoa = Pessoas(nome="Paulo", idade=30)
    print(pessoa)
    db_session.add(pessoa)
    db_session.commit()


# This function retrieves all records from the Pessoas table and prints them.
def consulta():
    pessoas = Pessoas.query.all()
    print(pessoas)


# This function updates a record in the Pessoas table.
def altera_pessoa():
    pessoa = Pessoas.query.filter_by(nome="Paulo").first()
    if pessoa:
        pessoa.idade = 31
        db_session.commit()


# This function deletes a record from the Pessoas table.
def deleta_pessoa():
    pessoa = Pessoas.query.filter_by(nome="Paulo").first()
    pessoa.delete()


def insert_usuario(username, password):
    usuario = usuarios(username=username, password=password)
    usuario.save()


def consulta_usuarios():
    usuario = usuarios.query.all()
    print(usuario)


if __name__ == "__main__":
    # insere_pessoas()

    # altera_pessoa()

    # deleta_pessoa()

    # consulta()

    insert_usuario("admin", "321")

    insert_usuario("user", "abc")

    consulta_usuarios()
