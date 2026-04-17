f = int(input("enter your year of birth: "))
k = int(input("enter the current year: "))
j = int(input("enter your age: "))
if k - f == j or j+1 == k - f:
    print("your age is correct")
elif k - f != j:
    print("your age is incorrect")
    j = ("you are either " + str(k-f-1) + " or " + str(k-j + 1) + " years old")
if j%2==0:
    print("you are an even number year old")
else:
    print("you are an odd number year old")
