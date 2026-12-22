from fastapi import APIRouter
from app import crud
from app.schema import CondominioIn, CondominioOut


router = APIRouter(prefix="/condominios", tags=["Condominios"])
TABELA = "condominios"

@router.post("", response_model=CondominioOut, status_code=201)
def criar(dados: CondominioIn):
    crud.exigir_administradora(dados.administradora_id)
    return crud.criar(TABELA, dados.model_dump())


@router.get("", response_model=list[CondominioOut])
def listar():
    return crud.listar(TABELA)

@router.get("/{id}", response_model=CondominioOut)
def buscar(id : int):
    return crud.buscar(TABELA, id)

@router.put("/{id}", response_model=CondominioOut)
def atualizar(id : int, dados : CondominioIn):
    crud.exigir_administradora(dados.administradora_id)
    return crud.atualizar(TABELA, id, dados.model_dump())

@router.delete("/{id}", status_code=204)
def excluir(id : int):
    crud.excluir(TABELA, id)
