from random import randint

"""
o generator constrói fórmulas em forma clausal de Lukasiewicz baseado em hiperparâmetros,
de forma a facilitar a criação de exemplos em larga escala para os experimentos feitos.
"""

from translator import SCIPTranslator


class LClausalFormGenerator:

    def __init__(self, n: int, m: int, k: int):
        self.translator = SCIPTranslator()
        self.n = n
        self.m = m
        self.k = k

    def gen_term(self):
        num_literals = randint(1, self.n)
        literals = [
            (self.translator.var(str(randint(1, self.n))), bool(randint(0, 1)))
            for _ in range(num_literals)
        ]
        return self.translator.add_strong_disjunction(literals)

    def gen_L_clause(self):
        num_terms = randint(1, self.k)
        terms = [(self.gen_term(), bool(randint(0, 1))) for _ in range(num_terms)]

        return self.translator.add_strong_disjunction(terms)

    def gen_L_formula(self):
        clauses = [self.gen_L_clause() for _ in range(self.m)]
        return self.translator.add_weak_conjunction(clauses)

    def solve(self, debug=True) -> str:
        return self.translator.solve(debug=debug)
