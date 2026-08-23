from general_recursive_functions import Constant, Proj, Rho


Pred = Rho(Constant(0, 0), Proj(2, 1))


def main() -> None:
    assert Pred(0) == 0
    assert Pred(1) == 0
    assert Pred(2) == 1
    print(Pred)


if __name__ == "__main__":
    main()
