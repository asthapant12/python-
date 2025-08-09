'''
sum1=1
sum2=1+2
sum3=1+2+3
sum4=1+2+3+4
sum5=1+2+3+4+5
sum(n)=1+2+3+4+5+----------n-1+n
sum(n)=sum(n-1)+n

'''
def sum(n):
    if(n==1):
        return 1

    return sum(n-1)+n
n=int(input("enter a number:"))
print(sum(n))