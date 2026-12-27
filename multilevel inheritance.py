class myclass1:
    def initialize(self):
        self.a = 50
        self.b = 20

class myclass2(myclass1):
    def addition(self):
        self.c = self.a + self.b
        print("the addition is" , self.c) 

class myclass3(myclass2):
    def subtraction(self):
        self.c = self. a - self.b
        print("the subtraction is" , self.c)

    def multiplication(self):
        self.c = self. a * self.b
        print("the multiplication is" , self.c)


m1= myclass3()
m1.initialize()
m1.addition()
m1.subtraction()
m1.multiplication()
