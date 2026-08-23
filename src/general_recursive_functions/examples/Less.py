import itertools

from general_recursive_functions import Composition
from general_recursive_functions.examples.And import And
from general_recursive_functions.examples.Geq import Geq
from general_recursive_functions.examples.Leq import Leq
from general_recursive_functions.examples.Not import Not


Less = Composition(And, Leq, Composition(Not, Geq))


def main() -> None:
    xs = range(0, 5)
    for x, y in itertools.product(xs, xs):
        assert Less(x, y) == (x < y)
    print(Less)


if __name__ == "__main__":
    main()
