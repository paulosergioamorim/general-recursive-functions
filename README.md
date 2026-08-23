# General Recursive Functions

Implementação de funções recursivas primitivas e mu-recursivas (gerais) em Python.

## Conceitos

A teoria das funções recursivas formaliza o conceito de métodos efetivos de computação na lógica matemática.

**Funções Recursivas Primitivas**
As funções recursivas primitivas foram definidas historicamente para computações numéricas sobre os números naturais. A classe de funções recursivas primitivas é definida em termos de funções base (função zero, sucessor e projeção) e duas operações de fechamento: composição e recursão primitiva. A maior parte das funções de aritmética elementar, como adição, multiplicação e exponenciação, pode ser definida por recursão primitiva.

**Funções Recursivas Gerais (mu-recursivas)**
As funções recursivas gerais estendem as funções primitivas para abranger todas as funções computáveis. O desenvolvimento formal da teoria de funções recursivas demonstrou que essa classe coincide com o modelo matemático de computação efetiva. A inclusão do operador de minimização não-limitada (mu) permite cálculos iterativos sem limites pré-definidos, refletindo a capacidade de abstração da completude de Turing.

## Estrutura do Repositório

O repositório está organizado para separar os operadores matemáticos centrais de suas aplicações práticas:

```
src
└── general_recursive_functions
    ├── examples/
    └── __init__.py
```

O módulo central em `__init__.py` implementa a base algébrica do projeto:

* Classes iniciais: `Successor`, `Constant`, `Proj`.
* Operadores de recursão primitiva: `Composition`, `Rho`.
* Operador de minimização: `Mu`.

O diretório `examples/` importa essa base estrutural para construir lógicas e operações matemáticas complexas:

* Aritmética básica: `Add.py`, `Sub.py`, `Mul.py`, `Div.py`.
* Comparações numéricas: `Eq.py`, `Less.py`, `Geq.py`.
* Operadores lógicos: `And.py`, `Or.py`, `Not.py`.
* Operações complementares: `Isqrt.py`, `Gcd.py`, `Lcm.py`, `Cantor.py`.

## Como Executar

O projeto define mapeamentos de execução no arquivo `pyproject.toml`.

Para rodar os módulos, execute os exemplos diretamente pelo terminal:

```bash
uv run example-add
uv run example-mul
uv run example-isqrt
```

## Pré-requisitos

* Python 3.12+
* `uv` (opcional)

**Execução**

### Com `uv`:

```bash
uv run example-add
```

### Sem `uv`:

Execute o módulo desejado:

```bash
python -m general_recursive_functions.examples.Add
# ou
python src/general_recursive_functions/examples/Add.py
```
