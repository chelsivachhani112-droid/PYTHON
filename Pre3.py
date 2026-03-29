a=int(input("Enter a number: "))
b=int(input("Enter b number:"))
c=int(input("Enter c number:"))
if(a>b and a>c and a>50 and a%2==0):
    print("a is the greatest number")       
elif(b>a and b>c and b>50 and b%2==0 ):
    print("b is the greatest number")
else:
    if(c>50 and c%2==0):
        print("c is the greatest number")
    else:
        print("No number satisfies all conditions")
