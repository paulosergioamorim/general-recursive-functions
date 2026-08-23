from general_recursive_functions import Composition, Proj
from general_recursive_functions.examples.Add import Add

DoubleIt = Composition(Add, Proj(1, 1), Proj(1, 1))


def main() -> None:
    xs = range(10)
    for x in xs:
        assert DoubleIt(x) == x * 2
    print(DoubleIt)


if __name__ == "__main__":
    main()
