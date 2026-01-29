class RateofInterest:
    interest = 0.05   # class variable (shared by all objects)

    def __init__(self, name, loan):
        self.name = name
        self.loan = loan

    def calc_interest(self):
        print("The total interest for", self.name, "is:", self.loan * self.interest)


p1 = RateofInterest("sree", 500000)
#p1.interest = 0.02   # (optional) object-specific interest
p1.calc_interest()

p2 = RateofInterest("lakshmi", 500000)
p2.calc_interest()
