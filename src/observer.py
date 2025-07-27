class Observer:

    def __init__(
        self,
        control,
        register_observer = False,
        replace = False,
    ):
        if register_observer:
            control.register_observer(self, replace)
        # observations
        self.rules         = []
        self.weight_rules  = []
        self.output_atoms  = []
        self.output_terms  = []
        self.statements    = []
        self.base          = None         # (program, old consts, new consts)
        self.specification = None         # (program, old consts, new consts)
        self.constants_nb  = ("", [], []) # (program,         [],         [])

    #
    # control object observer
    #

    def rule(self, choice, head, body):
        self.rules.append((choice, head, body))

    def weight_rule(self, choice, head, lower_bound, body):
        self.weight_rules.append((choice, head, lower_bound, body))

    def output_atom(self, symbol, atom):
        self.output_atoms.append((symbol, atom))

    def output_term(self, symbol, condition):
        self.output_terms.append((symbol, condition))

  