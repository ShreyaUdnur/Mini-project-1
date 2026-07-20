num=int(input('enter a number:'))
fact=1
if num<1:
    print('Factorial does not exist for',num,'negative numbers')
elif num==0:
    print('Factorial of 0 is 1')
else:
    for i in range(1,num+1):
        fact=fact*i
        print('The factorial of',num,'is',fact)