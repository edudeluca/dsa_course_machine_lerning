# Curso de Machine Learning — Data Science Academy (DSA)

Repositório pessoal dedicado exclusivamente ao acompanhamento, prática e consolidação de aprendizado do curso de **Machine Learning** da **Data Science Academy (DSA)**.

## Objetivo

O foco deste repositório é o **aprendizado prático e autônomo**. Os notebooks aqui armazenados reúnem:

- **Laboratórios (`Lab*.ipynb`):** estudos guiados com teoria, demonstrações matemáticas e exemplos práticos em Python.
- **Listas de Exercícios (`Exercicio*.ipynb`):** exercícios práticos para resolução própria, enriquecidos quando necessário com referências matemáticas (fórmulas, definições e casos de borda) para permitir o estudo sem consulta a fontes externas.

## Estrutura do Repositório

```text
.
├── .agents/
│   └── skills/
│       └── gerar-testes-exercicios/
│           └── SKILL.md        # Skill do Antigravity (!gerar-testes)
├── AGENTS.md                   # Regras de workspace para o Antigravity (modo tutor)
├── README.md                   # Documentação geral do repositório
├── Cap03/                      # Matemática e Estatística Aplicada Para DS, ML e IA
│   ├── Lab1.ipynb              # Lab 1: Representando Equações via Programação
│   └── Exercicio1.ipynb        # Lista de Exercícios 1 (formato LeetCode)
└── tests/                      # Verificações automatizadas (separadas dos notebooks)
    ├── runner.py               # Motor de avaliação (Accepted / Wrong Answer / Runtime Error)
    └── Cap03/
        └── exercicio1_tests.py # Casos de teste visíveis e ocultos (sem código de resposta)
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

## Verificação Automatizada (Estilo LeetCode)

Os exercícios seguem o formato **estilo LeetCode**: cada questão especifica a assinatura da função, restrições e exemplos, trazendo apenas um *stub* vazio para você implementar.

- **No Jupyter Notebook:** execute a célula de configuração no início e, após resolver cada exercício, rode `verificar(N, sua_funcao)` ou `verificar_todos(globals())` ao final.
- **Via terminal:** você também pode avaliar todas as funções salvas no notebook executando:

  ```bash
  python tests/Cap03/exercicio1_tests.py
  ```

Os arquivos em `tests/` armazenam apenas entradas e saídas esperadas pré-calculadas (sem soluções de referência), mantendo o foco no aprendizado.

## Assistência com IA (Antigravity)

Este repositório inclui o arquivo [`AGENTS.md`](./AGENTS.md) na raiz, descoberto automaticamente pelo **Antigravity** como regra de workspace sempre ativa.

Ele instrui o agente a atuar como um **tutor de estudos**, oferecendo explicações conceituais, fórmulas matemáticas, dicas progressivas e revisão de código — **sem entregar respostas prontas** dos exercícios.

### Gerar Testes para Novos Exercícios (`!gerar-testes`)

Ao adicionar novos notebooks de exercícios (ex.: `Cap04/Exercicio2.ipynb`), use a palavra-chave **`!gerar-testes`** no chat do Antigravity:

```text
!gerar-testes Cap04/Exercicio2.ipynb
```

Isso aciona a skill [`gerar-testes-exercicios`](./.agents/skills/gerar-testes-exercicios/SKILL.md) para adaptar o notebook ao estilo LeetCode e gerar automaticamente a suíte de testes separada em `tests/`.
