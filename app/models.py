from app import db, app


class Estudante(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    colegio = db.Column(db.String(120))
    idade = db.Column(db.Integer)
    cidade = db.Column(db.String(100))
    cpf = db.Column(db.Integer)
    turma = db.Column(db.Integer)
    senha = db.Column(db.String())

    def __init__(self, id, nome, email, colegio, idade, cidade, cpf, turma, senha):
        self.id = id
        self.nome = nome
        self.email = email
        self.colegio = colegio
        self.idade = idade
        self.cidade = cidade
        self.cpf = cpf 
        self.turma = turma 
        self.senha = senha

class Voluntario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String())
    cpf = db.Column(db.String())
    cidade = db.Column(db.String())
    email = db.Column(db.String())

    def __init__(self, id, nome, cpf, cidade, email):
        self.id = id 
        self.nome = nome
        self.cpf = cpf
        self.cidade = cidade 
        self.email = email 

class CoordenadorTurma(db.Model):
    id = db.Column(db.String(), primary_key=True)
    nome = db.Column(db.String())
    cpf = db.Column(db.String())
    turma = db.Column(db.Integer)
    senha = db.Column(db.String())
    cidade = db.Column(db.String())

    def __init__(self, id, nome, cpf, turma, senha, cidade):
        self.id = id 
        self.nome = nome 
        self.cpf = cpf
        self.turma = turma
        self.senha = senha 
        self.cidade = cidade

with app.app_context():
    db.create_all()  