# 1. Celcius to Ferenhite

def convert(temp):
    return ((temp * 9/5) + 32)
temp=int(input("Enter value : "))
print(f"Temperature is : = {convert(temp)}K")


# 2. Gross Salary
basic=float(input("Enter the basic salary : "))
da=float(input("Enter the da salary : "))
hra=float(input("Enter the hra salary : "))

gross=basic+da+hra
print(f"The gross salary is : {gross}")




# 3.Even and Odd

num=(int(input("Enter the value : ")))
if num%2 == 0:
    print("Number is even")
else:
    print("Number is odd")




# 4.maximum and minimum

num1=1
num2=2
num3=3
maximum_number=max(num1,num2,num3)
minimum_number=min(num1,num2,num3)
print(f"max Number is : = {maximum_number}" )
print(f"min Number is : = {minimum_number}")


# 5. print in ascending order -1
n=int(input("How many number : "))
nums=[]
for _ in range(n):
    nums.append(int(input()))
print("Ascending",*sorted(nums))


# 6. Which accept a number n, and print all prime factor of n.
def prime_factors(n):
    factors = []
    for i in range(2, n + 1):
        while n % i == 0:
            factors.append(i)
            n //= i
    return factors
n = int(input("Enter a number: "))
print("Prime factors:", prime_factors(n))  


# 7.Co-prime
import math
a=int(input("Enter a : "))
b=int(input("Enter b : "))
if math.gcd(a,b) == 1:
    print(f"{a},{b} are co-prime")
else:
    print(f"{a},{b} are not co-prime")



# 8. binary equivalent
n=int(input("Enter the number : "))
binary=""
while n>0:
    binary=str(n%2) + binary
    n//=2
print(binary)
    
    
   


        




