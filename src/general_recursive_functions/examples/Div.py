from general_recursive_functions import Composition, Constant, Proj, Rho, Successor
from general_recursive_functions.examples.Eq import Eq
from general_recursive_functions.examples.If import If
from general_recursive_functions.examples.Pred import Pred
from general_recursive_functions.examples.Rest import Rest

Div = Rho(
    Constant(1, 0),
    Composition(
        If,
        Composition(
            Eq,
            Composition(Pred, Proj(3, 3)),
            Composition(Rest, Proj(3, 1), Proj(3, 3)),
        ),
        Composition(Successor(), Proj(3, 2)),
        Proj(3, 2),
    ),
)


def main() -> None:
    import itertools

    xs = range(10)
    for x, y in itertools.product(xs, xs[1:]):
        assert Div(x, y) == int(x / y)
    print(Div)


if __name__ == "__main__":
    main()
