d={"name":"surya",
    "age":45}

print(d)

e={"name":"surya",
    "age":45,
    "f":["items",1,"gram"]
}
print(e["f"][0].upper())


# tuple
t=("one",2)
print(t)
print(t[0])
print(t.count("one"))

t=("one",2,3,5,"seven",8,5,5,5,5)
print(t.count(5))

# set
s={1,2}
print(s)
e=[1,3,3,3,5,6]
print(set(e))

# list comprehension

list=[]
for i in range(1,6):
    print(i)
    

n=[x for x in range(5) if x%2==0]
print(n)





for i in range(1,20,2):
    print(i)


# # n=int(input("enter the number:"))
# for i range(0,20,n+1):
#     i+=n+1
#     print(i)

# while i<=20:
#     i+=n+1
# print(i)

# n=int(input("enter the number:"))

n=[0,1,2,3,4,5]
for i in n:
    i+=i+1
    print(i)

# n=[1,2,3,4,5]
# sum=0
# while i<=20:
#      sum+=i
# print(i)



n=0
s=2
while n<=20:
    print(n,end="\n")
    n=n+s
    s=s+1
    
