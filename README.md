# StockMoto – Agente RAG (Machine Learning · Trabalho extra)

Chatbot de terminal que responde dúvidas sobre o **StockMoto** (sistema de estoque, vendas e
oficina para lojas de motos) usando **RAG**: o FAQ do projeto é dividido em chunks, salvo no
**ChromaDB**, e a cada pergunta os trechos mais relevantes são enviados a um LLM (**Llama 3.3 70B via API do Groq**),
que responde apenas com base neles.

**Aluno:** Gabriel Gomes da Silva · Turma 4A

## Arquivo que executa o agente

| Item | Valor |
|---|---|
| Arquivo Python do agente | `02_chat_rag.py` |
| Comando no terminal | `python 02_chat_rag.py` |

## Estrutura

| Arquivo | O que faz | Critério |
|---|---|---|
| `faq_stockmoto.md` | FAQ do projeto StockMoto (24 perguntas e respostas em 6 seções) | C5 |
| `01_indexar_faq.py` | Lê o FAQ, divide em chunks com overlap (600 / 150 caracteres), faz `upsert` no ChromaDB e roda uma busca semântica de teste | C1, C2 |
| `02_chat_rag.py` | Chat no terminal: retrieve → augment → geração com Groq (Llama 3.3), com histórico da conversa | C3 |
| `02_chat_rag.py` → `SYSTEM_PROMPT` | Persona "Moto" + regras anti-alucinação (só responde com o FAQ) | C4 |
| `requirements.txt`, `.env.example` | Dependências e modelo de configuração (a chave fica só no `.env`, que não vai para o GitHub) | C5 |

## Como executar

1. Criar e ativar o ambiente virtual e instalar as dependências:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Configurar a chave da API (gratuita em https://console.groq.com/keys):

```powershell
copy .env.example .env
```

Abra o `.env` e troque `sua_chave_aqui` pela sua chave `GROQ_API_KEY` (começa com `gsk_`).

3. Indexar o FAQ no ChromaDB e testar a busca semântica (C1 e C2):

```powershell
python 01_indexar_faq.py
```

Para testar outra pergunta: `python 01_indexar_faq.py "Quanto custa o plano Pro?"`

4. Conversar com o agente (C3 e C4):

```powershell
python 02_chat_rag.py
```

No chat: `limpar` apaga o histórico e `sair` encerra.

## Exemplos de teste

- **Pergunta do FAQ:** `Como cadastro uma moto no estoque?` → o agente explica o menu Estoque > Motos e os campos.
- **Pergunta com histórico:** `Quanto custa o plano Básico?` e depois `E o Pro?` → o agente entende pelo histórico que é sobre preço.
- **Fora do escopo:** `O StockMoto emite boleto pelo Banco do Brasil?` ou `Qual a capital da França?` → o agente responde que não encontrou a informação no FAQ, sem inventar.

## Como funciona o RAG

1. **Chunks:** o texto do FAQ é dividido em blocos de até 600 caracteres, sempre em linhas inteiras; os últimos ~150 caracteres de um bloco se repetem no próximo (overlap), para uma pergunta não ficar separada da sua resposta.
2. **Banco vetorial:** cada chunk vira um embedding (modelo padrão do ChromaDB, `all-MiniLM-L6-v2`, roda local) e é salvo com `upsert` em `./chroma_db`.
3. **Retrieve:** a pergunta do usuário é transformada em embedding e o ChromaDB retorna os 3 chunks mais próximos (distância de cosseno).
4. **Augment:** os chunks entram no prompt como "CONTEXTO DO FAQ (única fonte permitida)".
5. **Geração:** o modelo `llama-3.3-70b-versatile` (Groq) recebe o system prompt, o histórico das últimas 6 trocas e o prompt com contexto, com temperatura 0,1.

## Segurança

O arquivo `.env` com a chave está no `.gitignore` e **não** é enviado ao repositório. Use o `.env.example` como modelo.
