class Transaction:
    def __init__(self, vidpavnik, otrymuwach, amount):
        self.vidpavnik = vidpavnik
        self.otrymuwach = otrymuwach
        self.amount = amount

    def to_dict(self):
        return {
            "vidpavnik": self.vidpavnik,
            "otrymuwach": self.otrymuwach,
            "amount": self.amount
        }

