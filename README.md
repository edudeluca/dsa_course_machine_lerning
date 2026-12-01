# Curso de Machine Learning — Data Science Academy (DSA)

Repositório pessoal dedicado exclusivamente ao acompanhamento, prática e consolidação de aprendizado do curso de **Machine Learning** da **Data Science Academy (DSA)**.

## Objetivo

O foco deste repositório é o **aprendizado prático e autônomo**. Os notebooks aqui armazenados reúnem:

- **Laboratórios (`Lab*.ipynb`):** estudos guiados com teoria, demonstrações matemáticas e exemplos práticos em Python.
- **Listas de Exercícios (`Exercicio*.ipynb`):** exercícios práticos para resolução própria, enriquecidos quando necessário com referências matemáticas (fórmulas, definições e casos de borda) para permitir o estudo sem consulta a fontes externas.

## Estrutura do Repositório

```text
.
├── AGENTS.md                   # Regras de workspace para o Antigravity (modo tutor)
├── README.md                   # Documentação geral do repositório
└── Cap03/                      # Matemática e Estatística Aplicada Para DS, ML e IA
    ├── Lab1.ipynb              # Lab 1: Representando Equações via Programação
    └── Exercicio1.ipynb        # Lista de Exercícios 1: Matemática Fundamental com Python
```

Novos capítulos serão adicionados gradualmente no padrão `CapXX/` conforme o avanço no curso.

## Como Executar os Notebooks

### Pré-requisitos

- Python 3.10+
- Jupyter Notebook / JupyterLab (ou editor com suporte a notebooks, como VS Code / Antigravity IDE)

### Configuração do Ambiente Local

1. Crie e ative um ambiente virtual na raiz do projeto:

   **Windows (PowerShell):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **Linux / macOS:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Instale o Jupyter e o pacote auxiliar utilizado nos notebooks da DSA:

   ```bash
   pip install jupyter watermark
   ```

3. Inicie o Jupyter Notebook ou abra os arquivos `.ipynb` diretamente no editor:

   ```bash
   jupyter notebook
   ```

## Assistência com IA (Antigravity)

Este repositório inclui o arquivo [`AGENTS.md`](./AGENTS.md) na raiz, descoberto automaticamente pelo **Antigravity** como regra de workspace sempre ativa.

Ele instrui o agente a atuar como um **tutor de estudos**, oferecendo explicações conceituais, fórmulas matemáticas, dicas progressivas e revisão de código — **sem entregar respostas prontas** dos exercícios.
