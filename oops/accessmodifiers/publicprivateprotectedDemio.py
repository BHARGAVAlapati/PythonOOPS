# implementation of access modifier public, private , protected

# account balance , debit , credit

class Account:

    def accountBalance(self,balance):
        self.__banace = balance # 
    def credit (self , creditAmount):
        self.__banace = self.__banace +creditAmount

    def debit(self , debitAmount):
        if debitAmount <= self.__banace :
            self.__banace -= debitAmount
            print("current balance is :" , self.__banace)

        else : print(" debit requested amount is high")
    
    def seeBalance(self):
        print(self.__banace)
    
acc = Account()

acc.accountBalance(1500)
acc.credit(500)

# print(acc.__banace) this will split error
acc.seeBalance()
acc.debit(800)






