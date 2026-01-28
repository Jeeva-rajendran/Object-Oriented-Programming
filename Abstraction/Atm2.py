from Atm import atm

class myatm(atm):

    def __init__(self,pin=123456,balance = 0,card_insert=False):
        self.pin = pin
        self.balance = balance
        self.card_insert = card_insert

    def insert_card(self):
        print("Card inserted successfully")
        self.card_insert = True
        return self.card_insert

    def enter_pin(self):
        if self.card_insert:
            new_pin = int(input("Enter the 6 digit pin number:"))
            if new_pin == self.pin :
                print("Valid Pin")
                return True
            else:
                print("Wrong pin")
                return False
        else:
            print("First insert the card")
            return False

    def cash_deposit(self,amt):
        if self.card_insert and self.enter_pin:
            if amt > 0:
                self.balance+=amt
                print("Cash deposited successfully")
            else:
                print("Invalid amount")
        else:
            print("First insert the card and enter the valid pin")

    def cash_withdraw(self,amt):
        if self.card_insert and self.enter_pin:
            if amt > 0 and amt<=self.balance:
                self.balance-=amt
                print("Cash withdrawal successful")
            else:
                print("Invalid amount")
        else:
            print("First insert the card and enter the valid pin")

    def balance_enquiry(self):
        if self.card_insert and self.enter_pin:
            print(f"Balance : {self.balance}")




