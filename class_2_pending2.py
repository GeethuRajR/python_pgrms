n="surya"
a=45
print("name",n)
print("age",a)

print(f"Name is {n} and age is {a}")

print(n[::-1])


# list

n=[1,2,3,4,5]
print(len(n))

n=[1,2,3,4,5,"hai","hello"]
print(len(n))

print(n[2:3])

print(n[2])

print(n+["word"])

print(n*3)

n.append("one")
print(n)

n.pop(n[2])
print(n)


n.reverse()
print(n)


a=["a","b","m","j","x","e","k"]
a.sort()
print(a)


l1=[1,2,3]
l2=[4,5,6]
l3=[7,8,9]
l4=[l1,l2,l3]
print(l4)

print(l4[0][0])
print(l4[2][1])

m=[1,2,3,4,5]
m.pop(m[2])
print(m)




