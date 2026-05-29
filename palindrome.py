num=int(input("enter the number:"))
temp=num
reverse=0
while num>0:
    digit=num%10
    reverse=reverse*10+digit
    num=num//10
if temp==reverse:
    print("palindrome")
else:
    print("not palindrome")




# s = ["geeks", "geeg", "keek", "practice", "aa"]

# # Using filter() with lambda to find palindromes
# res = list(filter(lambda x: (x == "".join(reversed(x))), s))

# print(res)

s = ["geeks", "geeg", "keek", "practice", "aa"]
res = [x for x in s if x == x[::-1]]
print(res)



text=input("enter a string:")
if text==text[::-1]:
    print("palindrome")
else:
    print("not palindrome")


