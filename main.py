from fastapi import FastAPI
from sqlmodel import SQLModel, Field, create_engine, Session, select

app = FastAPI()

# BASE DE DATOS
sqlite_file = "database.db"
engine = create_engine(f"sqlite:///{sqlite_file}")

# MODELOS
class Usuario(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nombre: str
    edad: int

class Libro(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    titulo: str
    autor: str

# CREAR DB
@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

# CRUD USUARIOS
@app.post("/usuarios/")
def crear_usuario(usuario: Usuario):
    with Session(engine) as session:
        session.add(usuario)
        session.commit()
        session.refresh(usuario)
        return usuario

@app.get("/usuarios/")
def listar_usuarios():
    with Session(engine) as session:
        return session.exec(select(Usuario)).all()

# CRUD LIBROS
@app.post("/libros/")
def crear_libro(libro: Libro):
    with Session(engine) as session:
        session.add(libro)
        session.commit()
        session.refresh(libro)
        return libro

@app.get("/libros/")
def listar_libros():
    with Session(engine) as session:
        return session.exec(select(Libro)).all()