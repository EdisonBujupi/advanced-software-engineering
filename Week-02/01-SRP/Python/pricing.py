class Pricing:
    def price(self, plan, fee):
        return fee * 90 // 100 if plan == "STUDENT" else fee