"""
02_chat_rag.py
--------------
C3 - Chatbot RAG no terminal: retrieve (ChromaDB) + augment (contexto no prompt)
     + geração (LLM via API do Groq) + histórico da conversa.
C4 - System prompt com persona e regra anti-alucinação.

Antes, rode:  python 01_indexar_faq.py
Uso:          python 02_chat_rag.py
Comandos no chat:  sair  |  limpar (apaga o histórico)
"""

import os
import sys

import chromadb
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
MODELO = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
CHROMA_DIR = os.getenv("CHROMA_DIR", "chroma_db")
COLLECTION = os.getenv("CHROMA_COLLECTION", "faq_stockmoto")
TOP_K = 3                # quantos trechos do FAQ entram no contexto
MAX_TURNOS_HISTORICO = 6  # últimas perguntas/respostas mantidas na memória

MENSAGEM_FORA_DO_ESCOPO = (
    "Não encontrei essa informação no FAQ do StockMoto. "
    "Para esse assunto, fale com o suporte: suporte@stockmoto.app."
)

# ---------------------------------------------------------------- C4: system prompt
SYSTEM_PROMPT = f"""
Você é o Moto, assistente virtual do StockMoto, um sistema de controle de estoque,
vendas e oficina para lojas de motos. Fale em português do Brasil, de forma educada,
objetiva e amigável, em no máximo 5 frases.

REGRAS OBRIGATÓRIAS (anti-alucinação):
1. Responda SOMENTE com base no CONTEXTO DO FAQ enviado junto com a pergunta.
2. Se a resposta não estiver no contexto, NÃO invente, NÃO suponha e NÃO use
   conhecimento externo. Responda exatamente:
   "{MENSAGEM_FORA_DO_ESCOPO}"
3. Nunca invente preços, prazos, funcionalidades, telefones, e-mails ou links que
   não apareçam no contexto.
4. Se a pergunta não tiver relação com o StockMoto (ex.: receitas, futebol, política),
   explique gentilmente que só responde dúvidas sobre o StockMoto.
5. Use o histórico apenas para entender a conversa (ex.: "e no plano Pro?"),
   mas os fatos devem vir sempre do contexto do FAQ.
""".strip()


def conectar_chroma():
    cliente = chromadb.PersistentClient(path=CHROMA_DIR)
    try:
        colecao = cliente.get_collection(COLLECTION)
    except Exception:
        sys.exit("Coleção não encontrada. Rode primeiro: python 01_indexar_faq.py")
    if colecao.count() == 0:
        sys.exit("A coleção está vazia. Rode primeiro: python 01_indexar_faq.py")
    return colecao


# ---------------------------------------------------------------- C3: RAG
def retrieve(colecao, pergunta: str, k: int = TOP_K) -> list[str]:
    """Busca semântica dos trechos do FAQ mais parecidos com a pergunta."""
    res = colecao.query(query_texts=[pergunta], n_results=k)
    return res["documents"][0]


def augment(pergunta: str, trechos: list[str]) -> str:
    """Monta o prompt do usuário juntando o contexto recuperado e a pergunta."""
    contexto = "\n\n---\n\n".join(trechos)
    return (
        f"CONTEXTO DO FAQ (única fonte permitida):\n{contexto}\n\n"
        f"PERGUNTA DO USUÁRIO: {pergunta}"
    )


def gerar(cliente_ia, historico: list[dict], prompt: str) -> str:
    """Envia system prompt + histórico + nova mensagem ao LLM e devolve a resposta."""
    mensagens = (
        [{"role": "system", "content": SYSTEM_PROMPT}]
        + historico
        + [{"role": "user", "content": prompt}]
    )
    resposta = cliente_ia.chat.completions.create(
        model=MODELO,
        messages=mensagens,
        temperature=0.1,
    )
    return (resposta.choices[0].message.content or "").strip() or MENSAGEM_FORA_DO_ESCOPO


def main() -> None:
    if not API_KEY or API_KEY == "sua_chave_aqui":
        sys.exit("GROQ_API_KEY não encontrada. Copie .env.example para .env e coloque sua chave.")

    colecao = conectar_chroma()
    cliente_ia = Groq(api_key=API_KEY)
    historico: list[dict] = []

    print("=" * 64)
    print(" Moto - assistente do StockMoto (RAG + Groq)")
    print(f" Modelo: {MODELO} | Trechos no banco: {colecao.count()}")
    print(" Digite sua dúvida. Comandos: 'limpar' apaga o histórico, 'sair' encerra.")
    print("=" * 64)

    while True:
        try:
            pergunta = input("\nVocê: ").strip().lstrip("﻿")
        except (EOFError, KeyboardInterrupt):
            print("\nAté logo!")
            break

        if not pergunta:
            continue
        if pergunta.lower() in {"sair", "exit", "quit"}:
            print("Moto: Até logo! 🏍️")
            break
        if pergunta.lower() == "limpar":
            historico.clear()
            print("Moto: Histórico apagado.")
            continue

        # perguntas curtas de continuação ("E o Pro?") usam também a pergunta anterior na busca
        anterior = historico[-2]["content"] if historico else ""
        consulta = f"{anterior} {pergunta}" if anterior and len(pergunta) < 40 else pergunta

        trechos = retrieve(colecao, consulta)          # 1) retrieve
        prompt = augment(pergunta, trechos)             # 2) augment
        try:
            resposta = gerar(cliente_ia, historico, prompt)  # 3) generate
        except Exception as erro:
            print(f"Moto: Erro ao chamar a API do Groq: {erro}")
            continue

        print(f"\nMoto: {resposta}")

        # histórico guarda a pergunta original (sem o contexto) e a resposta
        historico.append({"role": "user", "content": pergunta})
        historico.append({"role": "assistant", "content": resposta})
        historico[:] = historico[-MAX_TURNOS_HISTORICO * 2:]


if __name__ == "__main__":
    main()
