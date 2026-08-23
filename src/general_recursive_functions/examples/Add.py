from general_recursive_functions import Composition, Proj, Rho, Successor


Add = Rho(Proj(1, 1), Composition(Successor(), Proj(3, 2)))


def main() -> None:
    x = 10
    y = 12
    assert Add(x, y) == x + y
    print(Add)


if __name__ == "__main__":
    main()
