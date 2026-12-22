from fastapi import APIRouter
from app import crud
from app.schema import ColaboradorIn, ColaboradorOut


router = APIRouter(prefix="/colaboradores", tags=["Colaboradores"])
TABELA = "colaboradores"

@router.post("", response_model=ColaboradorOut, status_code=201)
def criar(dados: ColaboradorIn):
    crud.exigir_administradora(dados.administradora_id)
    return crud.criar(TABELA, dados.model_dump())


@router.get("", response_model=list[ColaboradorOut])
def listar():
    return crud.listar(TABELA)

@router.get("/{id}", response_model=ColaboradorOut)
def buscar(id : int):
    return crud.buscar(TABELA, id)

@router.put("/{id}", response_model=ColaboradorOut)
def atualizar(id : int, dados : ColaboradorIn):
    crud.exigir_administradora(dados.administradora_id)
    return crud.atualizar(TABELA, id, dados.model_dump())

@router.delete("/{id}", status_code=204)
def excluir(id : int):
    crud.excluir(TABELA, id)
