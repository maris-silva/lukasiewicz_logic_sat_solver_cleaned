from typing import List, Tuple

from translator import SCIPTranslator


class LClausalFormReader:
    """Builds Łukasiewicz clausal formulas from explicit literal and term specs."""

    def __init__(self, translator: SCIPTranslator | None = None):
        self.translator = translator or SCIPTranslator()

    def read_term(self, literals: List[int], negate: bool = False):
        literal_tuples = []
        for literal in literals:
            value = abs(literal)
            negated = literal < 0
            literal_tuples.append((self.translator.var(str(value)), negated))

        term_var = self.translator.add_strong_disjunction(literal_tuples)
        if negate:
            term_var = self.translator._as_var(1 - term_var)
        return term_var

    def read_L_clause(self, terms: List[Tuple[List[int], bool]]):
        clause_terms = []
        for term in terms:
            if len(term) != 2:
                raise ValueError(
                    "Each term spec must be a pair (literals, negate). Found: "
                    + str(term)
                )

            literals, negate = term
            term_var = self.read_term(literals, negate=False)
            clause_terms.append(term_var)

        return self.translator.add_weak_conjunction(clause_terms)

    def solve(self, debug: bool = True) -> str:
        return self.translator.solve(debug=debug)
