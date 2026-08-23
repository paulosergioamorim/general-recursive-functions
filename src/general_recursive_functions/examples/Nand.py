from general_recursive_functions import Composition, Constant, Proj
from general_recursive_functions.examples.And import And
from general_recursive_functions.examples.If import If
from general_recursive_functions.examples.Not import Not


Nand = Composition(Not, And)

import itertools


def main() -> None:
    xs = [0, 1]
    for x, y in itertools.product(xs, xs):
        assert Nand(x, y) == (not (x and y))
    print(Nand)


if __name__ == "__main__":
    main()
