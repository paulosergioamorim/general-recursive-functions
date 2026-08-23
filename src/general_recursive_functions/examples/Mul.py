from general_recursive_functions import Composition, Constant, Proj, Rho
from general_recursive_functions.examples.Add import Add


Mul = Rho(Constant(1, 0), Composition(Add, Proj(3, 2), Proj(3, 3)))


def main() -> None:
    x = 6
    y = 19
    assert Mul(x, y) == x * y
    print(Mul)


if __name__ == "__main__":
    main()
