import itertools

from general_recursive_functions import Composition, Proj
from general_recursive_functions.examples.If import If
from general_recursive_functions.examples.Leq import Leq


Max = Composition(If, Leq, Proj(2, 2), Proj(2, 1))


def main() -> None:
    xs = range(0, 5)
    for x, y in itertools.product(xs, xs):
        assert Max(x, y) == max(x, y)
    print(Max)


if __name__ == "__main__":
    main()
