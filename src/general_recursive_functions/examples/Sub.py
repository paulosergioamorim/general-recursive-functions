from general_recursive_functions import Composition, Proj, Rho
from general_recursive_functions.examples.Pred import Pred


Rsub = Rho(Proj(1, 1), Composition(Pred, Proj(3, 2)))
Sub = Composition(Rsub, Proj(2, 2), Proj(2, 1))


def main() -> None:
    x = 9
    y = 6
    assert Sub(x, y) == x - y
    assert Sub(y, x) == 0
    print(Sub)


if __name__ == "__main__":
    main()
