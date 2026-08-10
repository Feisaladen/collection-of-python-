class Car:
 def  __init__(self,brand, color , speed=0):
  self.brand = brand
  self.color = color 
  self.speed = speed 


  def honk():
   print(f"{self.brand} is going beep bepp")

 def accelerate(self, amount) :
  self.speed += amount

 def brake(self):
  self.speed = 0 
  print(f"{self.brand} has stopped")


Car1 = Car("toyota" , "red")
Car1.accelerate(30)
Car1.accelerate(20)
Car1.brake()

#use case of super()
