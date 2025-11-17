a=int(input("enter a number :"))
b=int(input("enter a number :"))
c=int(input("enter a number :"))
def avg(*args):
    if len(args):
        total=sum(args)
        avg=total/len(args)
        print(avg)


avg(a,b,c)
