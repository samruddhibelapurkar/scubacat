#print('Hello sumago')
#name="samruddhi"
#age=20
#price=20.7
#print(name)
#print(age)
#print(price)
#a=(input("enter ypur name"))
#print(a)
i=1
while i<=10:
    if i>1:
        isPrime=True
    else:
        isprime=False
        j=2
        while j<i:
            if i%j=0:
                isprime=False
                break
            j+=1
            if isprime:
                print(i,"is a prrime number")
                myPrimeNumbers.append(i)
            else:
                print(i)
                i+=1
                print(myPrimeNumbers)
            
