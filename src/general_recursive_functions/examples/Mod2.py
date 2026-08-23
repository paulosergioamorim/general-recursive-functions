import itertools

from general_recursive_functions import Composition, Constant, Proj, Rho, Successor
from general_recursive_functions.examples.Eq import Eq
from general_recursive_functions.examples.If import If
from general_recursive_functions.examples.Pred import Pred
from general_recursive_functions.examples.Rest import Rest


Mod2 = Composition(Rest, Proj(1, 1), Constant(1, 2))


def main() -> None:
    xs = range(20)
    for x in xs:
        assert Mod2(x) == x % 2
    print(Mod2)


if __name__ == "__main__":
    main()
