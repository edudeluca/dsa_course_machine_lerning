"""Motor de avaliação estilo LeetCode para notebooks de exercícios.

Executa casos de teste visíveis e ocultos contra funções implementadas pelo
estudante, fornecendo feedback claro (Accepted, Wrong Answer, Runtime Error,
Not Implemented) sem expor implementações de referência.
"""

from __future__ import annotations

import json
import math
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable


@dataclass(frozen=True)
class CasoDeTeste:
    """Representa um único caso de teste (entrada -> saída esperada)."""

    args: tuple[Any, ...]
    expected: Any = None
    expected_exception: type[BaseException] | None = None
    hidden: bool = False
    descricao: str = ""
    comparator: Callable[[Any, Any], bool] | None = None


@dataclass(frozen=True)
class ExercicioSpec:
    """Metadados e conjunto de casos de teste de um exercício."""

    numero: int
    titulo: str
    nome_funcao: str
    casos: tuple[CasoDeTeste, ...]


def comparar_padrao(obtido: Any, esperado: Any, tol: float = 1e-6) -> bool:
    """Compara valores suportando floats, complexos, bools e coleções simples."""
    if isinstance(esperado, bool):
        return isinstance(obtido, bool) and obtido == esperado

    if isinstance(esperado, (int, float)) and isinstance(obtido, (int, float)):
        if isinstance(obtido, bool):
            return False
        return math.isclose(float(obtido), float(esperado), rel_tol=tol, abs_tol=tol)

    if isinstance(esperado, complex) or isinstance(obtido, complex):
        try:
            c_obt = complex(obtido)
            c_esp = complex(esperado)
        except (TypeError, ValueError):
            return False
        return (
            math.isclose(c_obt.real, c_esp.real, rel_tol=tol, abs_tol=tol)
            and math.isclose(c_obt.imag, c_esp.imag, rel_tol=tol, abs_tol=tol)
        )

    if isinstance(esperado, list) and isinstance(obtido, list):
        return len(obtido) == len(esperado) and all(
            comparar_padrao(a, b, tol=tol) for a, b in zip(obtido, esperado)
        )

    return obtido == esperado


def comparar_par_sem_ordem(obtido: Any, esperado: Any, tol: float = 1e-5) -> bool:
    """Compara tuplas/listas de 2 raízes (reais ou complexas) ignorando a ordem."""
    if not isinstance(obtido, (tuple, list)) or len(obtido) != 2:
        return False
    if not isinstance(esperado, (tuple, list)) or len(esperado) != 2:
        return False

    a1, a2 = obtido
    e1, e2 = esperado
    ordem_direta = comparar_padrao(a1, e1, tol=tol) and comparar_padrao(a2, e2, tol=tol)
    ordem_invertida = comparar_padrao(a1, e2, tol=tol) and comparar_padrao(a2, e1, tol=tol)
    return ordem_direta or ordem_invertida


def _formatar_args(args: tuple[Any, ...]) -> str:
    return ", ".join(repr(arg) for arg in args)


def executar_exercicio(
    spec: ExercicioSpec,
    func: Callable[..., Any] | None,
    verbose: bool = True,
) -> bool:
    """Executa todos os casos de teste de um exercício no estilo LeetCode."""
    cabecalho = f"Exercício {spec.numero}: {spec.titulo} ({spec.nome_funcao})"

    if func is None or not callable(func):
        if verbose:
            print(f"⚪ Not Implemented — {cabecalho}")
            print(f"   Defina a função `{spec.nome_funcao}` antes de verificar.")
        return False

    total = len(spec.casos)
    aprovados = 0
    primeiro_erro: str | None = None
    todos_none = True
    inicio = time.perf_counter()

    for idx, caso in enumerate(spec.casos, start=1):
        tipo_caso = "Caso Oculto" if caso.hidden else "Caso de Exemplo"
        etiqueta = f"Teste #{idx} ({tipo_caso})"
        if caso.descricao:
            etiqueta += f" — {caso.descricao}"

        try:
            resultado = func(*caso.args)
        except NotImplementedError:
            if verbose:
                print(f"⚪ Not Implemented — {cabecalho}")
                print("   Implemente o corpo da função para executar os testes.")
            return False
        except BaseException as exc:  # noqa: BLE001
            todos_none = False
            if caso.expected_exception is not None and isinstance(exc, caso.expected_exception):
                aprovados += 1
                continue

            if primeiro_erro is None:
                if caso.expected_exception is not None:
                    primeiro_erro = (
                        f"   {etiqueta}\n"
                        f"   Status: Runtime Error\n"
                        f"   Esperado: exceção {caso.expected_exception.__name__}\n"
                        f"   Obtido:   {type(exc).__name__}: {exc}"
                    )
                else:
                    detalhe_entrada = (
                        ""
                        if caso.hidden
                        else f"   Entrada:  {spec.nome_funcao}({_formatar_args(caso.args)})\n"
                    )
                    primeiro_erro = (
                        f"   {etiqueta}\n"
                        f"   Status: Runtime Error\n"
                        f"{detalhe_entrada}"
                        f"   Erro:     {type(exc).__name__}: {exc}"
                    )
            continue

        if resultado is not None:
            todos_none = False

        if caso.expected_exception is not None:
            if primeiro_erro is None:
                detalhe_entrada = (
                    ""
                    if caso.hidden
                    else f"   Entrada:  {spec.nome_funcao}({_formatar_args(caso.args)})\n"
                )
                primeiro_erro = (
                    f"   {etiqueta}\n"
                    f"   Status: Wrong Answer\n"
                    f"{detalhe_entrada}"
                    f"   Esperado: levantar {caso.expected_exception.__name__}\n"
                    f"   Obtido:   retornou {resultado!r}"
                )
            continue

        comparador = caso.comparator or comparar_padrao
        passou = comparador(resultado, caso.expected)
        if passou:
            aprovados += 1
        elif primeiro_erro is None:
            if caso.hidden:
                primeiro_erro = (
                    f"   {etiqueta}\n"
                    f"   Status: Wrong Answer (falha em caso oculto; revise restrições e casos de borda)."
                )
            else:
                primeiro_erro = (
                    f"   {etiqueta}\n"
                    f"   Status: Wrong Answer\n"
                    f"   Entrada:  {spec.nome_funcao}({_formatar_args(caso.args)})\n"
                    f"   Esperado: {caso.expected!r}\n"
                    f"   Obtido:   {resultado!r}"
                )

    duracao_ms = (time.perf_counter() - inicio) * 1000

    # Detecta stub vazio (`pass`), no qual todas as chamadas retornam None
    # e nenhum caso esperava exclusivamente None.
    esperava_algo_nao_none = any(
        c.expected_exception is not None or c.expected is not None for c in spec.casos
    )
    if todos_none and esperava_algo_nao_none and aprovados < total:
        if verbose:
            print(f"⚪ Not Implemented — {cabecalho}")
            print("   A função ainda está retornando None em todos os testes.")
        return False

    if aprovados == total:
        if verbose:
            print(f"✅ Accepted — {cabecalho} | {aprovados}/{total} testes ({duracao_ms:.2f} ms)")
        return True

    if verbose:
        print(f"❌ Failed — {cabecalho} | {aprovados}/{total} testes aprovados")
        if primeiro_erro:
            print(primeiro_erro)
    return False


def executar_suite(
    specs: dict[int, ExercicioSpec],
    namespace: dict[str, Any],
) -> tuple[int, int]:
    """Executa todos os exercícios de uma lista e imprime um placar consolidado."""
    print("=" * 68)
    print("RESULTADO DA VERIFICAÇÃO AUTOMATIZADA (ESTILO LEETCODE)")
    print("=" * 68)

    aprovados_total = 0
    for numero in sorted(specs):
        spec = specs[numero]
        func = namespace.get(spec.nome_funcao)
        if executar_exercicio(spec, func, verbose=True):
            aprovados_total += 1

    total = len(specs)
    print("-" * 68)
    print(f"Placar final: {aprovados_total}/{total} exercícios aprovados.")
    print("=" * 68)
    return aprovados_total, total


def carregar_funcoes_do_notebook(caminho_notebook: str | Path) -> dict[str, Any]:
    """Extrai e executa apenas células que definem funções (`def ...`) de um notebook.

    Útil para rodar a suíte pelo terminal sem disparar células de `pip`, magics (`%`)
    ou chamadas de `verificar(...)` duplicadas.
    """
    nb_path = Path(caminho_notebook)
    notebook = json.loads(nb_path.read_text(encoding="utf-8"))
    namespace: dict[str, Any] = {}

    for cell in notebook.get("cells", []):
        if cell.get("cell_type") != "code":
            continue
        source = "".join(cell.get("source", []))
        linhas_uteis = [
            linha
            for linha in source.splitlines()
            if not linha.lstrip().startswith(("!", "%"))
        ]
        codigo = "\n".join(linhas_uteis).strip()
        if not codigo:
            continue
        # Ignora células que são exclusivamente chamadas ao verificador
        if codigo.startswith(("verificar(", "verificar_todos(", "import sys")):
            continue
        if "def " in codigo:
            exec(compile(codigo, str(nb_path), "exec"), namespace)  # noqa: S102

    return namespace
