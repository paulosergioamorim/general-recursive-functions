from general_recursive_functions import Composition, Proj
from general_recursive_functions.examples.Less import Less

Gt = Composition(Less, Proj(2, 2), Proj(2, 1))


def main() -> None:
    import itertools

    xs = range(5)
    for x, y in itertools.product(xs, xs):
        assert Gt(x, y) == (x > y)
    print(Gt)


if __name__ == "__main__":
    main()
