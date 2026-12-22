from fastapi import HTTPException 
from psycopg import sql
from app.db import conectar

def _executar(query, valores=()):
    with conectar() as conn:
        return conn.execute(query, valores).fetchall()

def _um_ou_404(linhas):
    if not linhas:
        raise HTTPException(404, "Registro não encontrado.")
    return linhas[0]


def listar(tabela):
    query = sql.SQL("SELECT * FROM {} ORDER BY id").format(sql.Identifier(tabela))
    return _executar(query)

def buscar(tabela, id):
    query = sql.SQL("SELECT * FROM {} WHERE id = %s").format(sql.Identifier(tabela))
    return _um_ou_404(_executar(query,(id, )))

def criar(tabela, dados : dict):
    query = sql.SQL("INSERT INTO {} ({}) VALUES ({}) RETURNING *").format(
        sql.Identifier(tabela),
        sql.SQL(", ").join(map(sql.Identifier, dados)),
        sql.SQL(", ").join(sql.Placeholder() * len(dados)),
    )
    return _executar(query, list(dados.values()))[0]

def atualizar(tabela, id, dados : dict):
    campos = sql.SQL(", ").join(
        sql.SQL("{} = %s").format(sql.Identifier(c)) for c in dados
    )
    query = sql.SQL("UPDATE {} SET {} WHERE id = %s RETURNING *").format(
        sql.Identifier(tabela), campos
    )
    return _um_ou_404(_executar(query, [*dados.values(), id]))

def excluir(tabela, id):
    query = sql.SQL("DELETE FROM {} WHERE id = %s RETURNING id").format(
        sql.Identifier(tabela)
    )
    _um_ou_404(_executar(query, (id,)))

def exigir_administradora(id):
    if not _executar("SELECT 1 FROM administradoras WHERE id = %s", (id, )):
        raise HTTPException(404, "Administradora não encontada.")
