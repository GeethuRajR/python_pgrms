class Animal:
    def sound(self):
       print("Animals make sound")

class Dog(Animal):
    def bark(self):
      print("dog barks")

class cat(Dog):
    def meow(self):
        print("meow")

class pink(cat):
    def yellow(self):
        print("blue")



a=pink()
a.sound()
a.bark()
a.meow()
a.yellow()
