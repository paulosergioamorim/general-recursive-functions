import math
import sys

from general_recursive_functions import Composition, Constant, Proj, Rho, Successor
from general_recursive_functions.examples.Mul import Mul


Fac = Rho(
    Constant(0, 1), Composition(Mul, Composition(Successor(), Proj(2, 1)), Proj(2, 2))
)


def main() -> None:
    x = 6
    assert Fac(x) == math.factorial(x)
    print(Fac)


if __name__ == "__main__":
    main()
