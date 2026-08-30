from general_recursive_functions import Composition, Proj
from general_recursive_functions.examples.If import If
from general_recursive_functions.examples.Leq import Leq

Min = Composition(If, Leq, Proj(2, 1), Proj(2, 2))


def main() -> None:
    import itertools

    xs = range(5)
    for x, y in itertools.product(xs, xs):
        assert Min(x, y) == min(x, y)
    print(Min)


if __name__ == "__main__":
    main()
