from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/contas")


class ContaResponse(BaseModel):
    id: int
    nome: str
    saldo: float
    tipo: str  # Pessoa Física, Pessoa Jurídica


class ContaRequest(BaseModel):
    nome: str
    saldo: float
    tipo: str  # Pessoa Física, Pessoa Jurídica


@router.get("/", response_model=list[ContaResponse])
def listar_contas():
    return [
        ContaResponse(
            id=1,
            nome="Mateus Amauri",
            saldo=1.000,
            tipo="Pessoa Física"
        ),
        ContaResponse(
            id=2,
            nome="Roberto Fernandes",
            saldo=5.000,
            tipo="Pessoa Física"
        )
    ]


@router.post("/", response_model=ContaResponse, status_code=201)
def criar_conta(conta: ContaRequest):
    return ContaResponse(
        id=3,
        nome=conta.nome,
        saldo=conta.saldo,
        tipo=conta.tipo
    )
