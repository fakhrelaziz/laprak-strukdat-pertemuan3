"""
Pewarisan memungkinkan kita untuk mendefinisikan sebuah kelas yang mewarisi semua metode dan properti dari kelas lain.
class induk adalah kelas yang diwarisi, juga disebut kelas dasar.
class anak adalah kelas yang mewarisi dari kelas lain, juga disebut kelas turuna
"""

#Class induk
class Person:
     def __init__(self, fname, lname):
          self.firstname = fname
          self.lastname = lname

     def printname(self):
          print(self.firstname, self.lastname)


x = Person("John", "Doe")
x.printname()

"""
Untuk membuat kelas yang mewarisi fungsionalitas dari kelas lain, kirimkan kelas induk sebagai parameter saat membuat kelas turunan
"""
#Class anak
class Student(Person):
     pass #gunakan pass jika Anda tidak ingin menambahkan properti atau metode lain ke class tersebut

class Student(Person):
     def __init__(self, fname, lname):#__init__() Fungsi anak akan menimpa pewarisan fungsi induk __init__().
          Person.__init__(self, fname, lname)#mempertahankan pewarisan fungsi induk

"""
 super()fungsi yang akan membuat kelas anak mewarisi semua metode dan properti dari class induknya. tidak perlu menggunakan nama elemen induk, karena elemen tersebut akan secara otomatis mewarisi metode dan properti dari induknya
"""
class Student(Person):
     def __init__(self, fname, lname, year):
          super().__init__(fname, lname)
          self.graduationyear = year #menambahkan property ke class Student
     def welcome(self):
          print("Halo", self.firstname, self.lastname, self.graduationyear)


x = Student("fakhrel", "Aziz", 2025)
x.welcome()
