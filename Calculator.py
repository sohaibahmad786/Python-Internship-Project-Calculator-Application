num1=int(input("Enter First Number :"))
operator=input('(+,-,/,*):')
num2=int(input("Enter Second Number :"))
if(operator=='+'):
    print(num1+num2)
elif(operator=='-'):
    print(num1-num2)
elif(operator=='*'):
    print(num1*num2)
elif(operator=='/'):
    print(num1/num2)
else:
    print("Error")