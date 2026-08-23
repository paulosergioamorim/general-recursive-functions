from general_recursive_functions import Constant, Mu


NotHalt = Mu(Constant(1, 1))


def main() -> None:
    print(NotHalt)
    NotHalt()


if __name__ == "__main__":
    main()
