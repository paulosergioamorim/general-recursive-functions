from general_recursive_functions import Composition, Constant, Proj
from general_recursive_functions.examples.If import If

Or = Composition(If, Proj(2, 1), Constant(2, 1), Proj(2, 2))


def main() -> None:
    import itertools

    xs = [0, 1]
    for x, y in itertools.product(xs, xs):
        assert Or(x, y) == (x or y)
    print(Or)


if __name__ == "__main__":
    main()
