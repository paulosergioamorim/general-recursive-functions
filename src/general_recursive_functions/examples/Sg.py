from general_recursive_functions import Rho, Constant

Sg = Rho(Constant(0, 0), Constant(2, 1))


def main() -> None:
    assert Sg(0) == 0
    assert Sg(1) == 1
    assert Sg(2) == 1
    print(Sg)


if __name__ == "__main__":
    main()
