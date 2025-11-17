ch=input("enter a charecter")
def char(a):
    if a in '''aeiouAEIOU''':
        print(a,"is vowel")
    elif a in '''bcdfghjklmnpqrstwxyzBCDFGHJKLMNPQRSTVWXYZ''':
        print(a,"is consonant")
char(ch)
