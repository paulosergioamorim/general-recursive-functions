import itertools

from general_recursive_functions import Composition, Constant, Proj, Successor
from general_recursive_functions.examples.Add import Add
from general_recursive_functions.examples.Div import Div
from general_recursive_functions.examples.Mul import Mul


def cantor(x: int, y: int) -> int:
    return int(y + int(((x + y) * (x + y + 1)) / 2))


Cantor = Composition(
    Add,
    Proj(2, 2),
    Composition(
        Div,
        Composition(
            Mul,
            Composition(Add, Proj(2, 1), Proj(2, 2)),
            Composition(Successor(), Composition(Add, Proj(2, 1), Proj(2, 2))),
        ),
        Constant(2, 2),
    ),
)


def main() -> None:
    xs = range(8)
    xys = []
    for x, y in itertools.product(xs, xs):
        xy = Cantor(x, y)
        assert xy == cantor(x, y)
        assert all([x != xy for x in xys])
        xys.append(xy)
    print(Cantor)


if __name__ == "__main__":
    main()
