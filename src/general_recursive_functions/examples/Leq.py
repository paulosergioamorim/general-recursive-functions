import itertools

from general_recursive_functions import Composition
from general_recursive_functions.examples.IsZero import IsZero
from general_recursive_functions.examples.Sub import Sub


Leq = Composition(IsZero, Sub)


def main() -> None:
    xs = range(0, 5)
    for x, y in itertools.product(xs, xs):
        assert Leq(x, y) == (x <= y)
    print(Leq)


if __name__ == "__main__":
    main()
