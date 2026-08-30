from general_recursive_functions import Composition, Constant, Proj, Rho, Successor
from general_recursive_functions.examples.Eq import Eq
from general_recursive_functions.examples.If import If
from general_recursive_functions.examples.Pred import Pred

Rest = Rho(
    Constant(1, 0),
    Composition(
        If,
        Composition(Eq, Composition(Pred, Proj(3, 3)), Proj(3, 2)),
        Constant(3, 0),
        Composition(Successor(), Proj(3, 2)),
    ),
)


def main() -> None:
    import itertools

    xs = range(5)
    for x, y in itertools.product(xs, xs[1:]):
        assert Rest(x, y) == x % y
    print(Rest)


if __name__ == "__main__":
    main()
