salary=float(input("enter salary:"))
if(((salary)>50000) and (salary<100000)):
    bou=salary*0.1
    salary=salary+bou
    print("10% bou")
elif (salary >=100000):
    bou=salary*0.2
    salary=salary+bou
    print("20% bou")
else:
    print("no bou")
print("update salary:",salary)