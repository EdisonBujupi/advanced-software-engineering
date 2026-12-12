class Policy:
    def price(self, fee):
        return fee


class StudentPolicy(Policy):
    def price(self, fee):
        return fee * 90 // 100


class ProfessorPolicy(Policy):
    def price(self, fee):
        return fee * 80 // 100


class AlumniPolicy(Policy):
    def price(self, fee):
        return fee * 85 // 100


class PricingService:
    def __init__(self):
        self.plans = {}
        self.configure()

    def register(self, plan, rule):
        self.plans[plan] = rule

    def configure(self):
        self.register("STUDENT", StudentPolicy())
        self.register("PROFESSOR", ProfessorPolicy())
        self.register("ALUMNI", AlumniPolicy())

    def price(self, plan, fee):
        if plan in self.plans:
            return self.plans[plan].price(fee)
        return fee