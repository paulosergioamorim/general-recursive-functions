from general_recursive_functions import Constant, Rho


IsZero = Rho(Constant(0, 1), Constant(2, 0))


def main() -> None:
    assert IsZero(0) == 1
    assert IsZero(1) == 0
    print(IsZero)


if __name__ == "__main__":
    main()
