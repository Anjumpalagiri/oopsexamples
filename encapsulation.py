#encapsulation
#Bind the data and methods together inside a class
#is possible by using access specifiers like public,private and protected
class Bank:
    def __init__(self):
        self.__balance = 1000

    def show_balance(self):
        print(self.__balance)

b = Bank()
b.show_balance()
