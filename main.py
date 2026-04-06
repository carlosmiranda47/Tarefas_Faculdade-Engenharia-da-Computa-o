from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Permite que o Frontend acesse a API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/perfil")
def get_perfil():
    return {
        "nome": "Seu Nome Aqui",
        "objetivo": "Desenvolvedor Full Stack",
        "escolaridade": "Engenharia / Ciência da Computação",
        "experiencia": "Desenvolvimento de projetos acadêmicos e automação.",
        "projetos": [
            {"nome": "Experimento de Hidrostática", "descricao": "Simulador baseado no Teorema de Stevin."},
            {"nome": "Analisador de Circuitos", "descricao": "Ferramenta para tabelas verdade de portas lógicas."}
        ]
    }
