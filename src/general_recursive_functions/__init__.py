from functools import lru_cache


class GeneralRecursive:
    ninputs: int

    def __call__(self, *_args, **_kwds) -> int:
        raise NotImplementedError()

    def is_primitive_recursive(self) -> bool:
        raise NotImplementedError()


class PrimitiveRecursive(GeneralRecursive):
    def is_primitive_recursive(self) -> bool:
        return True


"""
Basic Primitive Recursive Functions Set
"""


class Successor(PrimitiveRecursive):
    """
    S(x) = x+1
    """

    def __init__(self):
        self.ninputs = 1

    def __call__(self, x: int) -> int:
        assert x >= 0
        return x + 1

    def __repr__(self) -> str:
        return "S"


class Constant(PrimitiveRecursive):
    """
    n: number of args
    k: non-negative integer to be returned
    C^n_k(x1,...,xn) = k
    """

    def __init__(self, n: int, k: int):
        assert n >= 0
        assert k >= 0
        self.ninputs = n
        self.k = k

    def __call__(self, *xs: int) -> int:
        assert len(xs) == self.ninputs
        return self.k

    def __repr__(self) -> str:
        return f"C^{self.ninputs}_{self.k}"


class Proj(PrimitiveRecursive):
    """
    n: number of args
    i: 1-index based argument to be returned
    P^n_i(x1,...,xn) = xi
    """

    def __init__(self, n: int, i: int):
        assert i >= 1 and i <= n
        self.ninputs = n
        self.i = i
        self._idx = i - 1

    def __call__(self, *xs: int) -> int:
        assert len(xs) == self.ninputs
        x = xs[self._idx]
        assert x >= 0
        return x

    def __repr__(self) -> str:
        return f"P^{self.ninputs}_{self.i}"


"""
Primitive Recursive Operators: Composition and Rho
"""


class Composition(GeneralRecursive):
    """
    h: n-ary function
    gs: n k-ary functions
    f(x1,...,xk) = h(g1(x1,...,xk),...,gn(x1,...,xk))
    """

    def __init__(self, h: GeneralRecursive, *gs: GeneralRecursive):
        assert h.ninputs >= 1
        assert len(gs) == h.ninputs
        assert all(g.ninputs == gs[0].ninputs for g in gs)
        self.h = h
        self.gs = gs
        self.ninputs = gs[0].ninputs

    @staticmethod
    @lru_cache(maxsize=1024)
    def _eval(h: GeneralRecursive, gs: tuple[GeneralRecursive, ...], *xs: int) -> int:
        args = [g(*xs) for g in gs]
        return h(*args)

    def __call__(self, *xs: int) -> int:
        return Composition._eval(self.h, self.gs, *xs)

    def __repr__(self) -> str:
        if len(self.gs) == 1:
            return f"({self.h} . {self.gs[0]})"
        return f"({self.h} . ({', '.join([repr(g) for g in self.gs])}))"

    def is_primitive_recursive(self) -> bool:
        return self.h.is_primitive_recursive() and all(
            g.is_primitive_recursive() for g in self.gs
        )


class Rho(GeneralRecursive):
    """
    g: n-ary function
    h: (n+2)-ary function
    f(x,y1,...,yn) =
        g(y1,...,yn)                      , if x == 0
        h(x-1,f(x-1,y1,...,yn),y1,...,yn) , otherwise
    """

    def __init__(self, g: GeneralRecursive, h: GeneralRecursive):
        assert g.ninputs + 2 == h.ninputs
        self.g = g
        self.h = h
        self.ninputs = g.ninputs + 1

    @staticmethod
    @lru_cache(maxsize=1024)
    def _eval(h: GeneralRecursive, g: GeneralRecursive, *xs: int) -> int:
        """
        Implementation with loop instead pure recursion
        to avoid RecursionError with large entries. Both
        are equivalent.

        Recursion based equivalent (non-static method):

        return (
            self.g(*xs[1:]) if xs[0] == 0 else
            self.h(xs[0]-1, self(xs[0]-1, *xs[1:]), *xs[1:])
        )
        """
        head = xs[0]

        if len(xs) == 1:
            """
            g is a 0-ary function
            """
            acc = g()
            for k in range(head):
                acc = h(k, acc)
            return acc

        tail = xs[1:]
        acc = g(*tail)
        for k in range(head):
            acc = h(k, acc, *tail)
        return acc

    def __call__(self, *xs: int) -> int:
        assert len(xs) == self.ninputs
        assert xs[0] >= 0
        return Rho._eval(self.h, self.g, *xs)

    def __repr__(self) -> str:
        return f"\u03c1({self.g}, {self.h})"

    def is_primitive_recursive(self) -> bool:
        return self.h.is_primitive_recursive() and self.g.is_primitive_recursive()


"""
Mu-Recursive Operator
"""


class Mu(GeneralRecursive):
    """
    f: (n+1)-ary function
    mu(f)(x1,...,xn) = min z st.
        f(z',x1,...,xn) > 0 for z' < z and
        f(z ,x1,...,xn) = 0
    """

    def __init__(self, f: GeneralRecursive):
        assert f.ninputs >= 1
        self.f = f
        self.ninputs = f.ninputs - 1

    @staticmethod
    @lru_cache(maxsize=1024)
    def _eval(f: GeneralRecursive, *xs: int) -> int:
        z = 0
        while f(z, *xs) != 0:
            z += 1
        return z

    def __call__(self, *xs: int) -> int:
        return Mu._eval(self.f, *xs)

    def __repr__(self) -> str:
        return f"\u00b5({self.f})"

    def is_primitive_recursive(self) -> bool:
        return False
