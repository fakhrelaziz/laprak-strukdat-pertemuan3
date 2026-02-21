"""
polymorphism digunakan dalam metode class, di mana dapat memiliki beberapa class dengan nama metode yang sama.
contoh,  memiliki tiga kelas: Car, Boat, dan Plane, dan semuanya memiliki metode yang disebut move()

"""

class Mobil:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Drive!")

class Kapal:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Sail!")

class Pesawat:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Fly!")

car1 = Car("Ford", "Mustang")       
boat1 = Boat("Ibiza", "Touring 20") 
plane1 = Plane("Boeing", "747")    

for x in (car1, boat1, plane1): #menggunakan perulangan untuk mencetak nilai pda setiap motede di dalam masing" class
  x.move()

"""
Polimorfisme Class Pewarisan 
bisa juga memiliki metode dengan nama yang sama, class anak mewarisi metode-metode dan properti dari class induk,
"""
class Vehicle:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Move!")

class Car(Vehicle):
  pass #mewarisi metode dan properti, terutama motode move()

class Boat(Vehicle):
  def move(self): #menimpa salah satu metode yang dimiliki class induk yaitu move()
    print("Sail!")

class Plane(Vehicle):
  def move(self): #menimpa salah satu metode yang dimiliki class induk yaitu move()
    print("Fly!")

car1 = Car("Ford", "Mustang")       
boat1 = Boat("Ibiza", "Touring 20") 
plane1 = Plane("Boeing", "747")     

for x in (car1, boat1, plane1):
  print(x.brand)
  print(x.model)
  x.move()