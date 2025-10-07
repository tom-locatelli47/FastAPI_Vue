from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Produto(BaseModel):
    id: int
    nome: str
    preco: float

produtos = [
    {"id": 1, "nome": "Esmeraldas do Caos", "preco": 900},
    {"id": 2, "nome": "Roda do Dharma", "preco": 1000},
    {"id": 3, "nome": "Maskara", "preco": 1200},
    {"id": 4, "nome": "Mascara perfeita do Kars", "preco": 1700},
    {"id": 5, "nome": "Hogyoku", "preco": 1100},
    {"id": 6, "nome": "Omnitrix", "preco": 1500},
    {"id": 7, "nome": "Esferas do Dragão", "preco": 1400},
    {"id": 8, "nome": "Fonte da Juventude", "preco": 1300},
]

ultimo_id_produto = 8

@app.get("/")
def hello():
    return {"mensagem": "Hello World"}

@app.get("/produtos", response_model=list[Produto])
def listar_produtos():
    return produtos

@app.get("/produtos/{id}", response_model=Produto)
def obter_produto(id: int):
    for produto in produtos:
        if produto["id"] == id:
            return produto
    return {"erro": "Produto não encontrado"}

class ProdutoCreate(BaseModel):
    nome: str
    preco: float

@app.post("/produtos/")
def criar_produto(produto: ProdutoCreate):
    global ultimo_id_produto
    novo_produto = {
        "id": ultimo_id_produto + 1,
        "nome": produto.nome,
        "preco": produto.preco
    }
    produtos.append(novo_produto)
    ultimo_id_produto += 1
    return novo_produto