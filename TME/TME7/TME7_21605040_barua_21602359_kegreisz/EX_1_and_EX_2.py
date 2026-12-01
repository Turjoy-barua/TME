"""
Exercice: TME7
Nom: BARUA et KEGREISZ
Date creation: 01/10/2026



TME 7 - Exercices 1 / 2 """


# ----------Exercice_1----------
def lgr(s):
    """Longueur de la chaîne s, sans utiliser len."""
    if s == "":                 
        return 0
    return 1 + lgr(s[1:])       


# ----------Exercice_2----------
def fib(n):
    """Complexité exponentielle."""
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


def fib_memo(n, memo=None):
    """mémoïsation -> O(n)."""
    if memo is None:
        memo = {}
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


def fib_iter(n):
    """Version avec une boucle : O(n)."""
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a