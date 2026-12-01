---
name: gerar-testes-exercicios
description: >-
  Gera verificações automatizadas no estilo LeetCode (contratos de função, stubs vazios
  e suítes de testes separadas com casos visíveis e ocultos, sem expor soluções) para
  notebooks de exercícios (`Exercicio*.ipynb`) do curso de Machine Learning da DSA.
  Ative esta skill sempre que o usuário usar a palavra-chave `!gerar-testes` ou pedir
  para criar testes automatizados / verificações no estilo LeetCode para exercícios.
---

# Skill: Gerar Testes Automatizados de Exercícios (Estilo LeetCode)

**Palavra-chave de ativação:** `!gerar-testes`
Exemplo de uso pelo usuário: `!gerar-testes Cap04/Exercicio2.ipynb` (ou apenas `!gerar-testes` com o notebook aberto).

## Regras Obrigatórias (Anti-Spoiler)

1. **Nunca escreva a resposta no notebook:** cada célula de exercício em `Exercicio*.ipynb` deve conter exclusivamente o *stub* da função (`def nome(...):` + `# Escreva sua solução abaixo` + `pass`).
2. **Nunca inclua implementações de referência nos testes:** o arquivo em `tests/` deve conter apenas casos de teste com entradas e **saídas esperadas pré-calculadas** (valores literais) ou exceções esperadas (`expected_exception`). Não coloque o algoritmo de solução dentro do arquivo de testes.
3. **Preserve o material original da DSA:** mantenha intactos os enunciados originais e eventuais seções `Referência Matemática`.
4. **Mantenha os testes fisicamente separados:** salve a suíte em `tests/<CapXX>/<nome_exercicio>_tests.py`, fora do notebook do estudante.

## Procedimento

### 1. Inspecionar o Notebook Alvo
- Leia completamente `<CapXX>/Exercicio<N>.ipynb`.
- Se algum exercício depender de fórmulas matemáticas, definições ou propriedades externas ainda ausentes no enunciado, adicione primeiro uma seção `#### Referência Matemática` (sem código).

### 2. Projetar o Contrato LeetCode de Cada Exercício
Para cada exercício do notebook:
- Defina uma função pura com nome claro em `snake_case` (em português), *type hints* nos parâmetros e retorno explícito (evite `input()` e `print()` dentro da função avaliada).
- Especifique claramente o comportamento em casos de borda (ex.: levantar `ValueError` para domínio inválido, retornar `None` quando não houver solução, etc.).
- Planeje:
  - **2 casos de exemplo públicos** (`hidden=False`), exibidos também na seção `#### Especificação (Estilo LeetCode)` do notebook;
  - **4 a 10 casos ocultos** (`hidden=True`), cobrindo casos comuns, valores extremos, entradas inválidas e casos de borda.

### 3. Reutilizar o Motor de Avaliação (`tests/runner.py`)
- Utilize `CasoDeTeste`, `ExercicioSpec`, `executar_exercicio`, `executar_suite` e `carregar_funcoes_do_notebook` de `tests/runner.py`.
- Caso o novo capítulo exija comparações específicas (ex.: vetores/matrizes NumPy, DataFrames Pandas ou métricas de Machine Learning com tolerância), adicione comparadores genéricos reutilizáveis em `tests/runner.py`.

### 4. Criar a Suíte Separada em `tests/<CapXX>/<nome>_tests.py`
- Garanta a existência de `tests/__init__.py` e `tests/<CapXX>/__init__.py`.
- Siga a estrutura de referência de `tests/Cap03/exercicio1_tests.py`:
  - Dicionário `EXERCICIOS: dict[int, ExercicioSpec]` com valores esperados literais pré-calculados;
  - Função `verificar(numero: int, func)` para validar um único exercício;
  - Função `verificar_todos(namespace)` para validar todos os exercícios via `globals()`;
  - Bloco `if __name__ == "__main__":` usando `carregar_funcoes_do_notebook` para permitir execução via terminal (`python tests/<CapXX>/<nome>_tests.py`).

### 5. Adaptar o Notebook `<CapXX>/Exercicio<N>.ipynb`
- Logo após a introdução dos exercícios, adicione uma célula de configuração importando `verificar` e `verificar_todos` do módulo de testes (ajustando `sys.path` para funcionar tanto a partir da raiz quanto da pasta do capítulo).
- Em cada exercício:
  1. Acrescente `#### Especificação (Estilo LeetCode)` na célula Markdown (assinatura, parâmetros/retorno, restrições e 2 exemplos).
  2. Preencha a célula de código do exercício apenas com o *stub* vazio (`pass`).
  3. Adicione logo abaixo uma célula de código contendo apenas `verificar(<numero>, <nome_da_funcao>)`.
- Ao final da lista de exercícios, adicione uma seção `### Verificação Geral (Placar Completo)` com a célula `verificar_todos(globals())`.

### 6. Validação Obrigatória
Antes de concluir, execute as verificações abaixo:
1. **Integridade do notebook:** confirme que o `.ipynb` é um JSON válido.
2. **Estado inicial (stubs vazios):** rode `python tests/<CapXX>/<nome>_tests.py` e confirme que todos os exercícios reportam `⚪ Not Implemented` sem erros de importação ou sintaxe.
3. **Sanidade dos casos de teste (em memória, sem salvar soluções):** valide via comando efêmero `python -c` (sem criar arquivos de solução no repositório) que soluções corretas atingem `✅ Accepted` em 100% dos exercícios, garantindo que não há erro nos valores esperados ou comparadores.
