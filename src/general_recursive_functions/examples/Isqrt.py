import math

from general_recursive_functions import Composition, Constant, Mu, Proj
from general_recursive_functions.examples.Exp import Exp
from general_recursive_functions.examples.Leq import Leq
from general_recursive_functions.examples.Sub import Sub


Isqrt = Composition(
    Sub,
    Mu(
        Composition(
            Leq,
            Composition(Exp, Proj(2, 1), Constant(2, 2)),
            Proj(2, 2),
        )
    ),
    Constant(1, 1),
)


def main() -> None:
    xs = range(0, 100)
    for x in xs:
        assert Isqrt(x) == math.isqrt(x)
    print(Isqrt)


if __name__ == "__main__":
    main()
