class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age

a1=student("Sree",25)
a2=student("Saniya",24)

print(a1.name)
print(a2.age)

class person:
    def __init__(self,name):
        self.name=name

p=person("priya")
print(p.name)

# inheritance
class animal:
    def eat(self):
        print("animal eats")

class dog(animal):
    def bark(self):
        print("dog barks")

d=dog()
d.eat()
d.bark()