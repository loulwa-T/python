class bank():
    def __init__(self,ballans,accountholder):
     self.ballans=ballans
     self.accountholdef=accountholder
    
    def deposit(self):
       a=int(input("What amount do you want to deposit?"))
       self.ballans=(self.ballans+a)
    def withdraw(self):
           b=int(input("What amount do you want to withdraw?"))
           if b>self.ballans:
            print("Cannot withdraw")
           else:
            self.ballans=(self.ballans-b)
    def display(self):
        print("Your balans is "+ str(self.ballans))
   


s1=bank(5,"bob")
s1.deposit()
s1.display()
s1.withdraw()
s1.display() 

