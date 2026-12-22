from datetime import date, datetime
from typing import Annotated
from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints


Texto = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=255)]
TextoCurto = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]
CPF = Annotated[str, StringConstraints(pattern=r"^[0-9]{11}$")]
CNPJ = Annotated[str, StringConstraints(pattern=r"^[0-9]{14}$")]
UF = Annotated[str, StringConstraints(to_upper=True, pattern="^[A-Za-z]{2}$")]
Email = Annotated[EmailStr, Field(max_length=255)]


class Entrada(BaseModel):
    model_config = ConfigDict(extra="forbid") # drop fields


class AdministradoraIn(Entrada):
    razao_social : Texto
    cnpj : CNPJ
    email : Email
    telefone : Annotated[str, Field(max_length=20)]


class AdministradoraOut(AdministradoraIn):
    id : int
    data_de_cadastro : datetime

class CondominioIn(Entrada):
    nome : Texto
    cnpj : CNPJ
    endereco : Texto
    cidade : TextoCurto
    uf : UF
    administradora_id : int = Field(gt=0)
    
class CondominioOut(CondominioIn):
    id : int

class ColaboradorIn(Entrada):
    nome : Texto
    cpf : CPF
    email : Email
    cargo : TextoCurto
    data_admissao : date
    administradora_id : int = Field(gt=0)
    
class ColaboradorOut(ColaboradorIn):
    id : int