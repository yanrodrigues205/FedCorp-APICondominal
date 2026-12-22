from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from psycopg import errors
from app.routers import administradora, colaboradores, condominios


app = FastAPI(title="API de Gestão Condominal")

app.include_router(administradora.router)
app.include_router(colaboradores.router)
app.include_router(condominios.router)

@app.exception_handler(errors.UniqueViolation)
def duplicado(request : Request, exc: errors.UniqueViolation):
    return JSONResponse({"detail": "CPF ou CNPJ já cadastrado."}, status_code=409)


@app.exception_handler(errors.ForeignKeyViolation)
def vinculo(request : Request, exc: errors.ForeignKeyViolation):
    return JSONResponse({"detail": "Operação não compactua com o vínculo de administradora."}, status_code=409)