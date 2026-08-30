from general_recursive_functions import (
    Composition,
    PrimitiveRecursive,
    Proj,
    Rho,
    Successor,
)


class Zero(PrimitiveRecursive):
    """
    Alternative definition uses only 1-ary Zero function instead all constant functions.
    """

    def __init__(self):
        self.ninputs = 1

    def __call__(self, x: int) -> int:
        return 0

    def __repr__(self) -> str:
        return "Z"


def main() -> None:
    Z = Zero()
    assert Z(1) == 0
    print(Z)
    # Use composition to build constant functions
    C_2_2 = Composition(
        Successor(), Composition(Successor(), Composition(Z, Proj(2, 1)))
    )
    assert C_2_2(4, 3) == 2
    print(C_2_2)
    # How to build general recursive functions that depends of 0-ary constant functions like Pred?
    Pred = Composition(Rho(Z, Proj(3, 1)), Proj(1, 1), Proj(1, 1))
    assert Pred(2) == 1
    print(Pred)


if __name__ == "__main__":
    main()
