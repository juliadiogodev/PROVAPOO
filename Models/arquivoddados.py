from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from Models.heroi import Base
import Models.missao

ENGINE = create_engine("sqlite:///guida.db", echo=False)

def criar_tabelas():
    Base.metadata.create_all(ENGINE)


def get_session():
    return sessionmaker(bind=ENGINE)()
