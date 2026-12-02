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

### Configuração do Ambiente Local (`venv`)

#### Por que usar uma `venv`?

Um ambiente virtual (`venv`) cria uma instalação isolada do Python dentro da pasta `.venv` (já ignorada pelo `.gitignore`). Usar uma `venv` é importante porque:

- **Evita conflitos de versões:** bibliotecas de Data Science e Machine Learning (`numpy`, `pandas`, `scikit-learn`, etc.) evoluem rápido; isolar o ambiente impede que este curso quebre outros projetos (ou o Python global do sistema).
- **Reprodutibilidade:** garante que todos os pacotes instalados aqui pertencem exclusivamente ao curso da DSA.
- **Limpeza fácil:** se algo der errado nas dependências, basta apagar a pasta `.venv` e recriá-la sem afetar o restante do computador.

#### Como criar e ativar

1. Crie e ative o ambiente virtual na raiz do projeto:

   **Windows (PowerShell):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
   *(Se o PowerShell bloquear a execução de scripts, rode uma vez: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.)*

   **Linux / macOS:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Instale o Jupyter, o `ipykernel` e o pacote auxiliar utilizado nos notebooks da DSA:

   ```bash
   python -m pip install jupyter ipykernel watermark
   ```

3. Inicie o Jupyter Notebook ou abra os arquivos `.ipynb` diretamente no editor:

   ```bash
   jupyter notebook
   ```

#### Como saber qual `venv` está ativa agora

- **No terminal:** quando a `venv` está ativa, o prompt passa a exibir o prefixo `(.venv)` no início da linha.
- **Confirmar o caminho do Python em uso:**
  - **Windows (PowerShell):**
    ```powershell
    (Get-Command python).Source
    echo $env:VIRTUAL_ENV
    ```
  - **Linux / macOS:**
    ```bash
    which python
    echo $VIRTUAL_ENV
    ```
  O caminho exibido deve apontar para dentro de `...\dsa_course_machine_lerning\.venv\...`.
- **Dentro de um Notebook:** verifique o **Kernel** selecionado no canto superior direito do editor ou execute em uma célula:
  ```python
  import sys
  print(sys.executable)
  ```

#### Como evitar esquecer de usar a `venv`

1. **Configure o interpretador padrão no editor (VS Code / Antigravity IDE):**
   - Pressione `Ctrl+Shift+P` → **`Python: Select Interpreter`** → escolha o Python dentro de `.venv`.
   - Com isso, novos terminais integrados ativam a `.venv` automaticamente.
2. **Use sempre `python -m pip` ao instalar pacotes:**
   - Prefira `python -m pip install nome_pacote` em vez de apenas `pip install nome_pacote`. Isso garante que o pacote seja instalado exatamente no Python que está ativo no momento.
3. **Selecione o kernel da `.venv` nos notebooks:**
   - Para que a `.venv` apareça sempre como opção explícita de kernel no Jupyter, registre-a uma vez (com a `.venv` ativa):
     ```bash
     python -m ipykernel install --user --name=dsa-ml --display-name="Python (DSA ML .venv)"
     ```
   - Sempre confira se o kernel do notebook é `Python (DSA ML .venv)` (ou `.venv`) antes de rodar `!pip install` ou importar bibliotecas.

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
