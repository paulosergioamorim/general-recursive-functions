from general_recursive_functions import Composition, Constant, Proj, Rho, Successor
from general_recursive_functions.examples.Add import Add
from general_recursive_functions.examples.Exp import Exp
from general_recursive_functions.examples.Leq import Leq


Isqrt = Rho(
    Constant(0, 0),
    Composition(
        Add,
        Proj(2, 2),
        Composition(
            Leq,
            Composition(Exp, Composition(Successor(), Proj(2, 2)), Constant(2, 2)),
            Composition(Successor(), Proj(2, 1)),
        ),
    ),
)
"""
Isqrt(0) = 0
Isqrt(x+1) = Isqrt(x) + Leq(Exp(Isqrt(x) + 1, 2), x)
"""


def main() -> None:
    import math

    xs = range(256)
    for x in xs:
        assert Isqrt(x) == math.isqrt(x)
    print(Isqrt)


if __name__ == "__main__":
    main()
