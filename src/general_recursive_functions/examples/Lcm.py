import itertools
import math

from general_recursive_functions import Rho, Mu, Proj, Constant, Composition
from general_recursive_functions.examples.Add import Add
from general_recursive_functions.examples.If import If
from general_recursive_functions.examples.IsZero import IsZero
from general_recursive_functions.examples.Max import Max
from general_recursive_functions.examples.Min import Min
from general_recursive_functions.examples.Nand import Nand
from general_recursive_functions.examples.Rest import Rest


Lcm = Composition(
    If,
    Composition(IsZero, Composition(Min, Proj(2, 1), Proj(2, 2))),
    Constant(2, 0),
    Composition(
        Add,
        Composition(Max, Proj(2, 1), Proj(2, 2)),
        Mu(
            Composition(
                Nand,
                Composition(
                    IsZero,
                    Composition(
                        Rest,
                        Composition(
                            Add, Composition(Max, Proj(3, 2), Proj(3, 3)), Proj(3, 1)
                        ),
                        Proj(3, 2),
                    ),
                ),
                Composition(
                    IsZero,
                    Composition(
                        Rest,
                        Composition(
                            Add, Composition(Max, Proj(3, 2), Proj(3, 3)), Proj(3, 1)
                        ),
                        Proj(3, 3),
                    ),
                ),
            )
        ),
    ),
)


def main() -> None:
    xs = range(0, 10)
    for x, y in itertools.product(xs, xs):
        assert Lcm(x, y) == math.lcm(x, y)
    print(Lcm)


if __name__ == "__main__":
    main()
