import sqlite3
from contextlib import closing
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

# O banco deve estar na mesma pasta deste arquivo
BANCO = Path(__file__).parent / "meu_banco.db"

app = FastAPI()


class Usuario(BaseModel):
    nome: str
    email: str


def conectar():
    conexao = sqlite3.connect(BANCO)
    return conexao


@app.get("/")
def pagina_inicial():
    return FileResponse(Path(__file__).parent / "index.html")


@app.post("/usuarios", status_code=201)
def inserir_usuario(usuario: Usuario):
    try:
        with closing(conectar()) as conexao:
            conexao.execute(
                "INSERT INTO usuarios (nome, email) VALUES (?, ?)",
                (usuario.nome, usuario.email),
            )
            conexao.commit()
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=409, detail="Email já cadastrado")
    return {"mensagem": "Usuário cadastrado"}
