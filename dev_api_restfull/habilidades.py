from flask_restful import Resource

lista_habilidades = [
    "Python",
    "Flask",
    "JavaScript",
    "React",
    "Java",
    "Spring",
    "C#",
    ".NET",
    "Go",
    "Kubernetes",
]


class Habilidades(Resource):
    def get(self):
        return {"habilidades": lista_habilidades}
