from general_recursive_functions import Composition, Constant, Proj
from general_recursive_functions.examples.If import If

And = Composition(If, Proj(2, 1), Proj(2, 2), Constant(2, 0))


def main() -> None:
    import itertools

    xs = [0, 1]
    for x, y in itertools.product(xs, xs):
        assert And(x, y) == (x and y)
    print(And)


if __name__ == "__main__":
    main()
