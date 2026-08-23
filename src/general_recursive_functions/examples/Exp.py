from general_recursive_functions import Composition, Constant, Proj, Rho
from general_recursive_functions.examples.Mul import Mul


Rexp = Rho(Constant(1, 1), Composition(Mul, Proj(3, 2), Proj(3, 3)))
Exp = Composition(Rexp, Proj(2, 2), Proj(2, 1))


def main() -> None:
    x = 2
    y = 6
    assert Exp(x, y) == x**y
    assert Exp(y, x) == y**x
    print(Exp)


if __name__ == "__main__":
    main()
