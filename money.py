from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass

class creditcard(Payment):
    def pay(self,amount):
        print("Paid{amount} using credit card")

class UPI(Payment):
    def pay(self,amount):
     

p1=creditcard()
p2=UPI()

p1.pay(500)
p2.pay(500)
