"""
01_indexar_faq.py
-----------------
C1 - Lê o FAQ do StockMoto, divide em chunks COM OVERLAP e salva no ChromaDB (upsert).
C2 - Faz uma busca semântica com uma pergunta de teste e mostra o trecho mais relevante.

Uso:
    python 01_indexar_faq.py
    python 01_indexar_faq.py "como cadastro uma moto?"   (pergunta de teste opcional)
"""

import os
import re
import sys

import chromadb
from dotenv import load_dotenv

load_dotenv()

FAQ_PATH = os.getenv("FAQ_PATH", "faq_stockmoto.md")
CHROMA_DIR = os.getenv("CHROMA_DIR", "chroma_db")
COLLECTION = os.getenv("CHROMA_COLLECTION", "faq_stockmoto")

CHUNK_SIZE = 600      # tamanho máximo de cada chunk (caracteres)
CHUNK_OVERLAP = 150   # quantos caracteres do fim de um chunk se repetem no próximo


def ler_faq(caminho: str) -> str:
    """Lê o arquivo do FAQ (texto/markdown)."""
    with open(caminho, "r", encoding="utf-8") as f:
        return f.read()


def dividir_em_chunks(texto: str, tamanho: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list[str]:
    """
    Divide o texto em chunks de até `tamanho` caracteres, respeitando o fim das linhas,
    e repete os últimos `overlap` caracteres de um chunk no início do próximo.
    O overlap evita que uma pergunta e sua resposta fiquem separadas sem contexto.
    """
    linhas = [l.strip() for l in texto.splitlines() if l.strip()]
    chunks, atual = [], ""

    for linha in linhas:
        # cada pergunta (P:) tenta começar junto com sua resposta no mesmo chunk
        if atual and len(atual) + len(linha) + 1 > tamanho:
            chunks.append(atual.strip())
            # overlap: aproveita o final do chunk anterior, começando numa linha inteira
            cauda = atual[-overlap:]
            corte = cauda.find("\n")
            atual = cauda[corte + 1:] if corte != -1 else cauda + "\n"
        atual += linha + "\n"

    if atual.strip():
        chunks.append(atual.strip())
    return chunks


def obter_colecao():
    """Abre (ou cria) o banco vetorial persistente do ChromaDB."""
    cliente = chromadb.PersistentClient(path=CHROMA_DIR)
    # embedding padrão do Chroma (all-MiniLM-L6-v2, roda local, sem custo de API)
    return cliente.get_or_create_collection(name=COLLECTION, metadata={"hnsw:space": "cosine"})


def indexar() -> None:
    texto = ler_faq(FAQ_PATH)
    chunks = dividir_em_chunks(texto)

    colecao = obter_colecao()
    ids = [f"faq-{i:03d}" for i in range(len(chunks))]
    metadados = [
        {"fonte": FAQ_PATH, "chunk": i, "pergunta": (re.search(r"P: (.+)", c) or [None, ""])[1]}
        for i, c in enumerate(chunks)
    ]
    colecao.upsert(ids=ids, documents=chunks, metadatas=metadados)

    print(f"FAQ lido: {FAQ_PATH} ({len(texto)} caracteres)")
    print(f"Chunks gerados: {len(chunks)} (tamanho={CHUNK_SIZE}, overlap={CHUNK_OVERLAP})")
    print(f"Upsert concluído na coleção '{COLLECTION}' em ./{CHROMA_DIR} -> {colecao.count()} registros\n")
    print("Exemplo de overlap (fim do chunk 0 / início do chunk 1):")
    print("  ...", chunks[0][-120:].replace("\n", " | "))
    print("  ", chunks[1][:120].replace("\n", " | "), "...\n")


def buscar(pergunta: str, k: int = 3) -> list[dict]:
    """Busca semântica: retorna os k chunks mais parecidos com a pergunta."""
    colecao = obter_colecao()
    res = colecao.query(query_texts=[pergunta], n_results=k)
    return [
        {"id": i, "texto": d, "distancia": dist}
        for i, d, dist in zip(res["ids"][0], res["documents"][0], res["distances"][0])
    ]


if __name__ == "__main__":
    indexar()

    pergunta_teste = sys.argv[1] if len(sys.argv) > 1 else "O sistema avisa quando uma peça está acabando?"
    print("=" * 70)
    print(f"Pergunta de teste: {pergunta_teste}")
    print("=" * 70)
    resultados = buscar(pergunta_teste)
    for pos, r in enumerate(resultados, 1):
        print(f"\n#{pos}  id={r['id']}  distância={r['distancia']:.3f}")
        print(r["texto"])
    print("\nTrecho mais relevante:", resultados[0]["id"])
