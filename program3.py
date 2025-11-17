age=int(input("enter a age : "))
def voter(x):
    if x>18:
        print("eligible for voting")
    else:
        print("not eligible for voting")
voter(age)
