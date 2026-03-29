num=int(input("enter a number :"))
if(((num % 2)==0)and ((num%3)==0)):
    print("div by both 2 and 3")
elif((num%2)==0):
    print("div by only 2")
elif((num%3)==0):
    print("div by only 3:")    
else:
    print("not div")