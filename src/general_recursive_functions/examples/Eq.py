from general_recursive_functions import Composition
from general_recursive_functions.examples.And import And
from general_recursive_functions.examples.Geq import Geq
from general_recursive_functions.examples.Leq import Leq

Eq = Composition(And, Leq, Geq)


def main() -> None:
    import itertools

    xs = [0, 1]
    for x, y in itertools.product(xs, xs):
        assert Eq(x, y) == (x == y)
    print(Eq)


if __name__ == "__main__":
    main()
