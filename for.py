l=[1,2,3,4,5]
for i in l:
    print(i)

l1=[10,20,25,30,35,60,70,93,55,79]
for i in l1:
    if i%2==0:
        print(i)
    elif i%5==0:
        print("divisible by 5")
    else:
        print("odd number")


n=1
for i in range(n,n+10):
    print(i)


# whileloop

# i=1
# while i<=5:
#     print(i)
#     i+=1



n=0
for i in range(2,10):
    print(n)    
    n+=1


# lambda

l=lambda a,b:a+b
print(l(2,6))


u=[1,2,3,4,5]
result=list(map(lambda x: x**2, u))
print(result)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers_iterator = filter(lambda x: x % 2 == 0, numbers)
even_numbers_list = list(even_numbers_iterator)
print(even_numbers_list) 
