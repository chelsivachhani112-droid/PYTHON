for n in range(1,16):
    
    if(n<=1):
        continue
    for i in range(2,n):
        if n%i==0:
            print(n,"not prime")
            break
    else:
        print(n,"Prime")
        


        # loop ma braeak hoi to for ni alig.. else ave