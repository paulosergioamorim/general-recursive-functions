from general_recursive_functions import Composition
from general_recursive_functions.examples.IsZero import IsZero
from general_recursive_functions.examples.Mod2 import Mod2


IsEven = Composition(IsZero, Mod2)


def main() -> None:
    xs = range(0, 100, 2)
    for x in xs:
        assert IsEven(x)
    print(IsEven)


if __name__ == "__main__":
    main()
