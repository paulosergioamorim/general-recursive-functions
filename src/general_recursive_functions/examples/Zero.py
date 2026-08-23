from general_recursive_functions import Constant


"""
Alternative definition uses Zero function and builts all constant functions with Zero, Successor, and Proj
"""
Zero = Constant(1, 0)
ZeroNoArgs = Constant(0, 0)


def main() -> None:
    assert ZeroNoArgs() == 0
    print(ZeroNoArgs)
    assert Zero(1) == 0
    print(Zero)


if __name__ == "__main__":
    main()
