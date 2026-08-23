from general_recursive_functions import Proj, Rho


If = Rho(Proj(2, 2), Proj(4, 3))


def main() -> None:
    y = 2
    z = 3
    assert If(1, y, z) == y
    assert If(0, y, z) == z
    print(If)


if __name__ == "__main__":
    main()
