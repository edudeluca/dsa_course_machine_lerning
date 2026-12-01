"""Suíte de testes estilo LeetCode para Cap03/Exercicio1.ipynb.

IMPORTANTE: Este arquivo contém apenas casos de teste com entradas e saídas
pré-calculadas. Nenhuma implementação de referência das soluções é incluída.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Callable

# Permite execução direta via terminal: `python tests/Cap03/exercicio1_tests.py`
_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from tests.runner import (  # noqa: E402
    CasoDeTeste,
    ExercicioSpec,
    carregar_funcoes_do_notebook,
    comparar_padrao,
    comparar_par_sem_ordem,
    executar_exercicio,
    executar_suite,
)

EXERCICIOS: dict[int, ExercicioSpec] = {
    1: ExercicioSpec(
        numero=1,
        titulo="Cálculo de Área de um Círculo",
        nome_funcao="calcular_area_circulo",
        casos=(
            CasoDeTeste(args=(1,), expected=3.141592653589793, descricao="raio unitário"),
            CasoDeTeste(args=(5,), expected=78.53981633974483, descricao="raio inteiro"),
            CasoDeTeste(args=(0,), expected=0.0, hidden=True, descricao="raio igual a zero"),
            CasoDeTeste(args=(2.5,), expected=19.634954084936208, hidden=True, descricao="raio decimal"),
            CasoDeTeste(args=(10,), expected=314.1592653589793, hidden=True, descricao="raio maior"),
            CasoDeTeste(args=(-3,), expected_exception=ValueError, hidden=True, descricao="raio negativo"),
        ),
    ),
    2: ExercicioSpec(
        numero=2,
        titulo="Conversão de Temperatura",
        nome_funcao="converter_temperatura",
        casos=(
            CasoDeTeste(args=(0, "C"), expected=32.0, descricao="ponto de congelamento C -> F"),
            CasoDeTeste(args=(212, "F"), expected=100.0, descricao="ponto de ebulição F -> C"),
            CasoDeTeste(args=(100, "C"), expected=212.0, hidden=True, descricao="ponto de ebulição C -> F"),
            CasoDeTeste(args=(32, "f"), expected=0.0, hidden=True, descricao="escala em minúscula"),
            CasoDeTeste(args=(-40, "C"), expected=-40.0, hidden=True, descricao="ponto de igualdade entre escalas"),
            CasoDeTeste(args=(-40, "F"), expected=-40.0, hidden=True, descricao="valor negativo F -> C"),
            CasoDeTeste(args=(37, "c"), expected=98.6, hidden=True, descricao="temperatura corporal"),
            CasoDeTeste(args=(25, "K"), expected_exception=ValueError, hidden=True, descricao="escala inválida"),
        ),
    ),
    3: ExercicioSpec(
        numero=3,
        titulo="Resolver uma Equação Linear",
        nome_funcao="resolver_equacao_linear",
        casos=(
            CasoDeTeste(args=(2, -10), expected=5.0, descricao="equação com solução positiva"),
            CasoDeTeste(args=(0, 5), expected=None, descricao="equação impossível (a = 0, b != 0)"),
            CasoDeTeste(args=(4, 0), expected=0.0, hidden=True, descricao="solução igual a zero"),
            CasoDeTeste(args=(-3, 9), expected=3.0, hidden=True, descricao="coeficiente a negativo"),
            CasoDeTeste(args=(0.5, 1.5), expected=-3.0, hidden=True, descricao="coeficientes decimais"),
            CasoDeTeste(args=(0, 0), expected="infinitas", hidden=True, descricao="identidade (a = 0, b = 0)"),
            CasoDeTeste(args=(0, -1), expected=None, hidden=True, descricao="impossível com b negativo"),
        ),
    ),
    4: ExercicioSpec(
        numero=4,
        titulo="Cálculo de Média Aritmética",
        nome_funcao="calcular_media",
        casos=(
            CasoDeTeste(args=([10, 20, 30],), expected=20.0, descricao="lista de inteiros"),
            CasoDeTeste(args=([2.5, 3.5],), expected=3.0, descricao="lista de decimais"),
            CasoDeTeste(args=([42],), expected=42.0, hidden=True, descricao="lista com um único elemento"),
            CasoDeTeste(args=([-5, 5, -10, 10],), expected=0.0, hidden=True, descricao="valores positivos e negativos"),
            CasoDeTeste(args=([-4, -6, -8],), expected=-6.0, hidden=True, descricao="todos negativos"),
            CasoDeTeste(args=([1, 2, 3, 4],), expected=2.5, hidden=True, descricao="média não inteira"),
            CasoDeTeste(args=([],), expected_exception=ValueError, hidden=True, descricao="lista vazia"),
        ),
    ),
    5: ExercicioSpec(
        numero=5,
        titulo="Determinar as Raízes de uma Equação Quadrática",
        nome_funcao="resolver_equacao_quadratica",
        casos=(
            CasoDeTeste(
                args=(1, -5, 6),
                expected=(3.0, 2.0),
                comparator=comparar_par_sem_ordem,
                descricao="duas raízes reais distintas (Delta > 0)",
            ),
            CasoDeTeste(
                args=(1, 0, 1),
                expected=(1j, -1j),
                comparator=comparar_par_sem_ordem,
                descricao="raízes puramente imaginárias (Delta < 0)",
            ),
            CasoDeTeste(
                args=(1, -2, 1),
                expected=(1.0, 1.0),
                comparator=comparar_par_sem_ordem,
                hidden=True,
                descricao="raiz real dupla (Delta = 0)",
            ),
            CasoDeTeste(
                args=(2, 5, -3),
                expected=(0.5, -3.0),
                comparator=comparar_par_sem_ordem,
                hidden=True,
                descricao="coeficiente a diferente de 1",
            ),
            CasoDeTeste(
                args=(1, 2, 5),
                expected=(-1 + 2j, -1 - 2j),
                comparator=comparar_par_sem_ordem,
                hidden=True,
                descricao="raízes complexas conjugadas completas",
            ),
            CasoDeTeste(
                args=(0, 2, 1),
                expected_exception=ValueError,
                hidden=True,
                descricao="caso degenerado (a = 0)",
            ),
        ),
    ),
    6: ExercicioSpec(
        numero=6,
        titulo="Calcular o Fatorial de um Número",
        nome_funcao="calcular_fatorial",
        casos=(
            CasoDeTeste(args=(0,), expected=1, descricao="caso base 0!"),
            CasoDeTeste(args=(5,), expected=120, descricao="fatorial de 5"),
            CasoDeTeste(args=(1,), expected=1, hidden=True, descricao="caso base 1!"),
            CasoDeTeste(args=(3,), expected=6, hidden=True, descricao="fatorial pequeno"),
            CasoDeTeste(args=(7,), expected=5040, hidden=True, descricao="fatorial intermediário"),
            CasoDeTeste(args=(10,), expected=3628800, hidden=True, descricao="fatorial de 10"),
            CasoDeTeste(args=(-1,), expected_exception=ValueError, hidden=True, descricao="entrada negativa"),
            CasoDeTeste(args=(-5,), expected_exception=ValueError, hidden=True, descricao="entrada negativa menor"),
        ),
    ),
    7: ExercicioSpec(
        numero=7,
        titulo="Sequência de Fibonacci",
        nome_funcao="gerar_fibonacci",
        casos=(
            CasoDeTeste(args=(0,), expected=[0], descricao="limite n = 0"),
            CasoDeTeste(args=(10,), expected=[0, 1, 1, 2, 3, 5, 8], descricao="termos até 10"),
            CasoDeTeste(args=(1,), expected=[0, 1, 1], hidden=True, descricao="limite n = 1"),
            CasoDeTeste(args=(2,), expected=[0, 1, 1, 2], hidden=True, descricao="limite n = 2"),
            CasoDeTeste(args=(21,), expected=[0, 1, 1, 2, 3, 5, 8, 13, 21], hidden=True, descricao="n pertence à sequência"),
            CasoDeTeste(args=(50,), expected=[0, 1, 1, 2, 3, 5, 8, 13, 21, 34], hidden=True, descricao="limite maior"),
            CasoDeTeste(args=(-3,), expected_exception=ValueError, hidden=True, descricao="limite negativo"),
        ),
    ),
    8: ExercicioSpec(
        numero=8,
        titulo="Cálculo de Juros Compostos",
        nome_funcao="calcular_juros_compostos",
        casos=(
            CasoDeTeste(
                args=(1000, 0.10, 2),
                expected=1210.0,
                comparator=lambda o, e: comparar_padrao(o, e, tol=1e-4),
                descricao="investimento básico",
            ),
            CasoDeTeste(
                args=(500, 0.05, 0),
                expected=500.0,
                comparator=lambda o, e: comparar_padrao(o, e, tol=1e-4),
                descricao="prazo zero",
            ),
            CasoDeTeste(
                args=(1000, 0.0, 5),
                expected=1000.0,
                comparator=lambda o, e: comparar_padrao(o, e, tol=1e-4),
                hidden=True,
                descricao="taxa zero",
            ),
            CasoDeTeste(
                args=(2000, 0.05, 3),
                expected=2315.25,
                comparator=lambda o, e: comparar_padrao(o, e, tol=1e-4),
                hidden=True,
                descricao="capitalização em 3 anos",
            ),
            CasoDeTeste(
                args=(1500, 0.08, 10),
                expected=3238.3874961790677,
                comparator=lambda o, e: comparar_padrao(o, e, tol=1e-4),
                hidden=True,
                descricao="prazo longo",
            ),
            CasoDeTeste(args=(-100, 0.05, 2), expected_exception=ValueError, hidden=True, descricao="capital negativo"),
            CasoDeTeste(args=(1000, -0.05, 2), expected_exception=ValueError, hidden=True, descricao="taxa negativa"),
            CasoDeTeste(args=(1000, 0.05, -1), expected_exception=ValueError, hidden=True, descricao="tempo negativo"),
        ),
    ),
    9: ExercicioSpec(
        numero=9,
        titulo="Conversão de Moedas",
        nome_funcao="converter_moeda",
        casos=(
            CasoDeTeste(args=(100, 0.92), expected=92.0, descricao="conversão padrão"),
            CasoDeTeste(args=(50, 5.10), expected=255.0, descricao="taxa maior que 1"),
            CasoDeTeste(args=(0, 5.0), expected=0.0, hidden=True, descricao="valor zero"),
            CasoDeTeste(args=(123.45, 0.8), expected=98.76, hidden=True, descricao="valor decimal"),
            CasoDeTeste(args=(-10, 5.0), expected_exception=ValueError, hidden=True, descricao="valor negativo"),
            CasoDeTeste(args=(100, 0), expected_exception=ValueError, hidden=True, descricao="taxa igual a zero"),
            CasoDeTeste(args=(100, -2.5), expected_exception=ValueError, hidden=True, descricao="taxa negativa"),
        ),
    ),
    10: ExercicioSpec(
        numero=10,
        titulo="Verificar se um Número é Primo",
        nome_funcao="eh_primo",
        casos=(
            CasoDeTeste(args=(2,), expected=True, descricao="menor primo (único primo par)"),
            CasoDeTeste(args=(15,), expected=False, descricao="número composto ímpar"),
            CasoDeTeste(args=(-7,), expected=False, hidden=True, descricao="número negativo"),
            CasoDeTeste(args=(0,), expected=False, hidden=True, descricao="zero não é primo"),
            CasoDeTeste(args=(1,), expected=False, hidden=True, descricao="um não é primo"),
            CasoDeTeste(args=(3,), expected=True, hidden=True, descricao="primo pequeno"),
            CasoDeTeste(args=(4,), expected=False, hidden=True, descricao="número par composto"),
            CasoDeTeste(args=(9,), expected=False, hidden=True, descricao="quadrado de primo (3^2)"),
            CasoDeTeste(args=(29,), expected=True, hidden=True, descricao="primo intermediário"),
            CasoDeTeste(args=(49,), expected=False, hidden=True, descricao="quadrado de primo (7^2)"),
            CasoDeTeste(args=(97,), expected=True, hidden=True, descricao="primo abaixo de 100"),
            CasoDeTeste(args=(121,), expected=False, hidden=True, descricao="quadrado de primo (11^2)"),
            CasoDeTeste(args=(997,), expected=True, hidden=True, descricao="primo maior"),
        ),
    ),
}


def verificar(numero: int, func: Callable[..., Any]) -> bool:
    """Verifica a função de um único exercício pelo número (1 a 10)."""
    if numero not in EXERCICIOS:
        raise ValueError(f"Exercício {numero} não encontrado. Disponíveis: {sorted(EXERCICIOS)}")
    return executar_exercicio(EXERCICIOS[numero], func, verbose=True)


def verificar_todos(namespace: dict[str, Any]) -> tuple[int, int]:
    """Executa a suíte completa contra as funções definidas no notebook (`globals()`)."""
    return executar_suite(EXERCICIOS, namespace)


if __name__ == "__main__":
    notebook_padrao = _ROOT / "Cap03" / "Exercicio1.ipynb"
    caminho = Path(sys.argv[1]) if len(sys.argv) > 1 else notebook_padrao
    funcoes = carregar_funcoes_do_notebook(caminho)
    verificar_todos(funcoes)
