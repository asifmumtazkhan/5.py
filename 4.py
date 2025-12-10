class bank:
    def __init__(self):
        self.name=""
        self.bal=0
        self.pin=""
        self.menu()
    def menu(self):
        options =input('''
        1.Press 1 for seting Balance 
        2.Press 2 for setting Pin 
        3. Press 3 for setting Name
        4.Press 4 for withdrwal''')
        if options=="1":
            self.set_name()
        elif options=="2":
            self.set_bal()
        elif options=="3":
            self.set_pin()
        elif options=="4":
            self.withdraw()
    def set_name(self):
        new_name=input("enter your name")
        self.name=new_name
        self.menu()
    def set_bal(self):
        new_bal=int(input("enter your balance"))
        self.bal=new_bal
        self.menu()
    def set_pin(self):
        new_pin=input("enter your pin")
        self.pin=new_pin
        self.menu()
    def withdraw(self):
        pin=input("enter your pin")
        if self.pin==pin:
            amount=int(input("inter your amount"))
            if self.bal>amount:
                self.bal=self.bal-amount
                print("transaction is success")
                print(f"remaining amount{self.bal}")
        else:
            print("wrong pin try again")
            pin=input("enter your pin")
            if self.pin==pin:
                self.bal=self.bal-amount
                print("transaction is success")
                print(f"remaining amount{self.bal}")
            else:
                exit()
        self.menu()
c1=bank()
