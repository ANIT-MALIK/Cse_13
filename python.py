a=int(input("enter date: "))
if a<32:
    b=a%7
    print(b)
    if b==1:
        print('monday')
    elif b==2:
        print('tuesday')
    elif b==3:
        print('wednesday')
    elif b==4:
        print('thursday')
    elif b==5:
        print('friday')
    elif b==6:
        print("saturday")
    elif b==0:
        print('sunday')
else:
    print('mkc')