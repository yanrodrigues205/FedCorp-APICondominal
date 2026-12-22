from fastapi import APIRouter
from app import crud
from app.schema import AdministradoraIn, AdministradoraOut


router = APIRouter(prefix="/administradoras", tags=["Administradoras"])
TABELA = "administradoras"

@router.post("", response_model=AdministradoraOut, status_code=201)
def criar(dados: AdministradoraIn):
    return crud.criar(TABELA, dados.model_dump())


@router.get("", response_model=list[AdministradoraOut])
def listar():
    return crud.listar(TABELA)

@router.get("/{id}", response_model=AdministradoraOut)
def buscar(id : int):
    return crud.buscar(TABELA, id)

@router.put("/{id}", response_model=AdministradoraOut)
def atualizar(id : int, dados : AdministradoraIn):
    return crud.atualizar(TABELA, id, dados.model_dump())

@router.delete("/{id}", status_code=204)
def excluir(id : int):
    crud.excluir(TABELA, id)
