
class ATM():
    def __init__(self,account_holder,pin,balance=0):
        self.account_holder = account_holder
        self.pin = pin
        self.balance = balance
        self.amount=0
    def check_balance(self,entered_pin):
        print("-----Balance-----")
        print(f"Hi {self.account_holder} Your Balance is:", self.balance)
        # self.entered_pin = int(input("Enter the PIN: "))
        # if self.pin==self.entered_pin:
        # return
        # else:
        # print("incorrect pin")

    def  deposit(self,amount,entered_pin):
        print("Cash Deposit")
        # entered_pin = int(input("Enter the PIN: "))
        # if self.pin == entered_pin:
        print("Hi", self.account_holder)
        amount=float(input("Enter the amount to deposit: "))
        self.balance=self.balance+amount
        print(self.balance)
    def withdraw(self,amount,entered_pin):
        print("Hi", self.account_holder)
        print("-----Cash Withdraw-----")
        # entered_pin = int(input("Enter the PIN: "))
        # if self.pin==entered_pin:
        amount=float(input("Enter the amount to withdraw: "))
        if self.balance<amount and self.balance==0:
            print("Insufficient Balance")
        else:
            self.balance=self.balance-amount
            print("Your Current Balance is:",self.balance)

    def  change_pin(self, old_pin, new_pin):
        # self.pin = old_pin
        print("Hi", self.account_holder)
        print("-----Pin Change-----")
        old_pin = int(input("Enter your old  PIN: "))
        if self.pin == old_pin:
            new_pin = int(input("Enter the new PIN: "))
            self.pin=new_pin
            print("PIN Number changed successfully")
        else:
            print("Incorrect PIN")


a1=ATM("Aju",9496,1000)
a2=ATM("Sneha",1234,300)
a3=ATM("Vijay",2468)
atm_check={a1.pin:a1,a2.pin:a2,a3.pin:a3}
def get_account():
    pin=int(input("Enter your 4 digit Pin: "))
    if pin in atm_check:
        return atm_check[pin]
    else:
        print("Incorrect PIN")


while True:
    print("1.for Check Balance")
    print("2.for Deposit")
    print("3.for Withdraw")
    print("4.for Change PIN")
    print("5.Exit")
    choice = int(input("Enter your choice: "))
    pin_change = get_account()
    if choice == 1:
        pin_change.check_balance("")
        # a1.check_balance("")
    elif choice == 2:
        pin_change.deposit('', "")
        # a1.deposit('',"")
    elif choice == 3:
        pin_change.withdraw('', "")
        # a1.withdraw("","")
    elif choice == 4:
        pin_change.change_pin("","")
        # a1.change_pin("","")
    elif choice == 5:
        exit()
    else:
        print("Invalid Choice")

