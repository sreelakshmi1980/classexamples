class RateofInterest:
    def __init__(self, name, loan, interest):
        self.name = name
        self.loan = loan
        self.interest = interest

    def calc_interest(self):
        print("The total interest for", self.name, "is:", self.loan * self.interest)


p1 = RateofInterest("sree", 500000, 0.06)
p1.calc_interest()

p2 = RateofInterest("lakshmi", 500000, 0.05)
p2.calc_interest()
