from ortools.linear_solver.pywraplp import Solver, Variable

"""
o tradutor recebe o problema em formato de cláusulas e
oferece funções para traduzi-lo para um modelo de otimização linear, 
utilizando a biblioteca OR-Tools.
"""


class SCIPTranslator:
    def __init__(self):
        self.solver = Solver.CreateSolver("SCIP")
        self.vars = {}
        self.betas = []
        self._counter = 0

    def _get_unique_name(self, prefix="v"):
        self._counter += 1
        return f"{prefix}_{self._counter}"

    def _as_var(
        self, expression
    ):  # cria variável pra casos de negação de termos serem manipulados como variáveis auxiliares
        aux = self.solver.NumVar(0.0, 1.0, f"aux_{len(self.vars)}")
        self.solver.Add(aux == expression)
        return aux

    def var(self, num: str) -> Variable:  # creates variable
        name = f"x{num}"
        if name not in self.vars:
            self.vars[name] = self.solver.NumVar(0.0, 1.0, name)
        return self.vars[name]

    def beta(self) -> Variable:  # creates beta
        beta = self.solver.NumVar(0.0, 1.0, f"beta_{len(self.betas)}")
        self.betas.append(beta)
        return beta

    def add_strong_disjunction(self, literals: list[tuple[Variable, bool]]) -> Variable:
        """
        Retorna variável representando a disjunção forte das variáveis passadas, as quais podem
        ser literais ou termos.
        """
        first_var, first_neg = literals[0]

        if len(literals) == 1:
            return first_var if not first_neg else self._as_var(1 - first_var)

        for sec_var, sec_neg in literals[1:]:
            beta = self.beta()
            if sec_neg:
                sec_var = self._as_var(1 - sec_var)
            junção = self.var(f"disj_{first_var}_{sec_var})")
            self.solver.Add(first_var + sec_var >= junção)
            self.solver.Add(first_var + sec_var <= junção + beta)
            self.solver.Add(junção >= beta)
            first_var = junção
            first_neg = False

        return first_var  # retorna a variável final representando a disjunção forte

    def add_weak_conjunction(self, literals: list[Variable]) -> None:
        """
        Retorna variável representando a conjunção fraca das variáveis passadas, que devem ser Ł clauses.
        Essa variável é maximizada para garantir a satisfatibilidade da cláusula.
        """
        first_var = literals[0]

        if len(literals) > 1:
            for sec_var in literals[1:]:
                beta = self.beta()
                junção = self.var(f"conj_{first_var}_{sec_var})")
                self.solver.Add(junção <= first_var)
                self.solver.Add(junção <= sec_var)
                self.solver.Add(junção >= first_var - beta)
                self.solver.Add(junção >= sec_var - 1 + beta)
                first_var = junção

        self.solver.Maximize(
            first_var
        )  # define a variável final como a função objetivo a ser maximizada para garantir a satisfatibilidade da cláusula
        return

    def solve(self, debug=True) -> str:
        if debug:
            print("Modelo em formato LP:")
            print(self.solver.ExportModelAsLpFormat(False))
        status = self.solver.Solve()
        if status == Solver.OPTIMAL:
            obj_val = self.solver.Objective().Value()
            if obj_val > 0.99:
                print(f"Satisfatível (Obj: {obj_val:.2f})")
                if debug:
                    for name, v in self.vars.items():
                        print(f"{name}: {v.solution_value()}")
                    for i, b in enumerate(self.betas):
                        print(f"beta_{i}: {b.solution_value()}")
                return "SAT"
            else:
                print(f"Insatisfatível (Obj: {obj_val:.2f})")
                return "UNSAT"
        else:
            print("Insatisfatível")
            return "UNSAT"
