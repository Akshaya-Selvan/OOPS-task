from abc import ABC,abstractmethod
class Payment(ABC):
    @abstractmethod
    def process_payment(self,amount):
        pass
    def display_message(self):
        print("Payment Processing Started")

class UPI(Payment):
    def process_payment(self,amount):
        self.display_message()
        f=amount+amount*0.02
        print(f"UPI Payment of {amount} processed successfully. \nTotal amount deducted: {f:.2f}")
class CreditCard(Payment):
    def process_payment(self,amount):
        self.display_message()
        f=amount+amount*0.05
        print(f"Credit Card Payment of {amount} processed successfully. \nTotal amount deducted: {f:.2f}")
class NetBanking(Payment):
    def process_payment(self,amount):
        self.display_message()
        print(f"Net Banking Payment of {amount} processed successfully.\nNo transaction fee applied.")
u=UPI()
c=CreditCard()
n=NetBanking()
amount=int(input("Enter the amount to pay:"))
def main():
    print( "Options:")
    print("1. UPI Payment")
    print("2. Credit Card Payment")
    print("3. Net Banking Payment")
    print("4. Exit")
    option=int(input("Enter your choice(1-4):"))
    if option==1:
        u.process_payment(amount)
        main()
    elif option==2:
        c.process_payment(amount)
        main()
    elif option==3:
        n.process_payment(amount)
        main()
    else:
        pass
    
main()
