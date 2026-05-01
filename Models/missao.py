from sqlalchemy import Column, Integer, String, ForeignKey
from Models.base import Base
from Models.heroi import Heroi


class Missao(Base):
    __tablename__ = "missoes"

    id = Column(Integer(), primary_key=True, autoincrement=True)
    titulo = Column(String(), nullable=False)
    descricao = Column(String())
    recompensa_xp = Column(Integer())
    status = Column(String(), default="pendente")

    heroi_id = Column(Integer, ForeignKey("herois.id"))

    def __init__(self, titulo, descricao, xp, heroi_id):
        self.titulo = titulo
        self.descricao = descricao
        self.recompensa_xp = xp
        self.heroi_id = heroi_id
        self.status = "pendente"

    def resumo(self):
        return f"[{self.id}] {self.titulo} - {self.status} (XP {self.recompensa_xp})"

def concluir_missao(self: int) -> Missao:
    s = sessionmaker

    try:
        Missao = s.query(Missao).filter_by(id=self).first()
        if not Missao:
            raise ValueError(f"Missao {self} não encontrada.")
        Missao.concluida = True 
        s.commit()
        s.refresh(Missao)
        return Missao
    except Exception as e:
        s.rollback()
        raise e
    finally:
        s.close()



   