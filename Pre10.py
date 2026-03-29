marks=float(input("enter marks : "))
if(marks>=90):
    print("excellent")
elif( (70<=marks<=89)and ((marks%2)==0)):
    print("very good ")
elif((50<=marks<=69)or((marks%5)==0)):
    print("good")
else:
    print("needs improve")