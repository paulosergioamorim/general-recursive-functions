import math

from general_recursive_functions import Composition, Constant, Proj
from general_recursive_functions.examples.And import And
from general_recursive_functions.examples.If import If
from general_recursive_functions.examples.Not import Not
from general_recursive_functions.examples.Or import Or


Xor = Composition(
    Or,
    Composition(
        And,
        Proj(2, 1),
        Composition(Not, Proj(2, 2)),
    ),
    Composition(
        And,
        Proj(2, 2),
        Composition(Not, Proj(2, 1)),
    ),
)

import itertools


def main() -> None:
    xs = [0, 1]
    for x, y in itertools.product(xs, xs):
        assert Xor(x, y) == (x ^ y)
    print(Xor)


if __name__ == "__main__":
    main()
