from Models.heroi import Heroi
from Models.missao import Missao
from Models.arquivoddados import get_session

def registrar_heroi(nome, classe):
    s = get_session()
    h = Heroi(nome, classe)
    s.add(h)
    s.commit()
    s.refresh(h)
    return h

def listar_herois():
    s = get_session()
    return s.query(Heroi).all()


def buscar_heroi(id):
    s = get_session()
    return s.query(Heroi).filter_by(id=id).first()


def remover_heroi(id):
    s = get_session()
    h = s.query(Heroi).filter_by(id=id).first()
    if h:
        s.query(Missao).filter_by(heroi_id=id).delete()
        s.delete(h)
        s.commit()