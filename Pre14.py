marks=[45,82,67,90,33,76]
print(marks)
for i in marks:
    if(i>=80):
        print(i,"grad A")
    elif(i>=60):
        print(i,"grad B")
    elif(i>=40):
        print(i,"grad C")
    else:
        print(i,"fail")
     