class bikeShop:
    def __init__(self, stock):
        self.stock = stock
    def displayBike(self):
        print("List of Bikes available for rent: ", self.stock)
    def rentForBike(self,q):
        if q <= 0:
            print("Please enter a positive number of bikes to rent.")
        elif q > self.stock:
            print("Enter the value less than stock available.")
        else:
            self.stock = self.stock - q
            print("Total prices", q * 100)
            print("Total Bikes",self.stock)

while True:
    obj=bikeShop(100)
    uc=int(input('''
    Display Bike available for rent: 1
    Rent for Bike: 2
    Exit: 3
    '''))
    if uc==1:
        obj.displayBike()
    elif uc==2:
        n=int(input("Enter the number of bikes you want to rent: "))
        obj.rentForBike(n)
    else:
        break
    


