from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

CLIENTES = []


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)


class Usuario(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(nullable=False)
    Email: Mapped[str]
