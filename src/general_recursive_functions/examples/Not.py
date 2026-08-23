from general_recursive_functions import Constant, Rho


Not = Rho(Constant(0, 1), Constant(2, 0))


def main() -> None:
    assert Not(0) == 1
    assert Not(1) == 0
    print(Not)


if __name__ == "__main__":
    main()
