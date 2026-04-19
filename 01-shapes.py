def square():
    n=int(input("please enter your integer side length:"))
    for i in range(n):
        if i==0 or i==(n-1):
            print(n*" *")
        else:
            print(" *"+((n-2)*("  "))+" *")

def Xsquare():
    n=int(input("please enter your integer side length:"))
    for i in range(n):
        for j in range(n):
            if i==0 or i==(n-1) or j==0 or j==(n-1) or i+j==n-1 or i==j:
                print(end=" *")
            else:
                print(end="  ")
        print()

def rectangle():
    x=int(input("please enter integer length:"))
    y=int(input("please enter integer width:"))
    for n in range(y):
        for i in range(x):
            if i==0 or i==x-1 or n==0 or n==y-1:
                print(end=" *")
            else:
                print(end="  ") 
        print()

def unsymmetric_diamond():
    number=input("please enter your odd number:")
    t=1
    print((int(number))*"*")
    for i in range(int((int(number)+1)/2)-1,0,-1):
        print(i*"*",t*" ",i*"*",sep="")
        t+=2
    t-=2
    for i in range(2,int((int(number)+1)/2)):
        t-=2
        print(i*"*",t*" ",i*"*",sep="")

def symmetric_diamond():
    n=int(input("please enter your integer diameter length:"))
    for i in range(n):
            for j in range(n):
                if (i>=j and i+j>=(n-1)):
                    print(end=" *")
                else:
                    print(end="  ")
            print()
    for i in range(n):
            for j in range(n):
                if (i<=j and i+j<=(n-1)):
                    print(end=" *")
                else:
                    print(end="  ")
            print()

def right_triangle():
    n=int(input("please enter your integer side length:"))
    for i in range(n):
        for j in range(n):
            if i==(n-1) or j==0 or i==j:
                print(end=" *")
            else:
                print(end="  ")
        print()

def reverse_right_triangle():
    n=int(input("please enter your integer side length:"))
    for i in range(n):
        for j in range(n):
            if i==0 or j==0 or  i+j==n-1:
                print(end=" *")
            else:
                print(end="  ")
        print()

def butterfly():
    n=int(input("please enter your integer side length:"))
    for i in range(n):
            for j in range(n):
                if j==0 or j==(n-1) or (i>=j and i+j<=(n-1)) or (i<=j and i+j>=(n-1)):
                    print(end=" *")
                else:
                    print(end="  ")
            print()

def window():
    n=int(input("please enter your integer side length:"))
    for i in range(n):
            for j in range(n):
                if i==0 or j==0 or i==n-1 or j==n-1 or j==int(n/2) or i==int(n/2):
                    print(end=" *")
                else:
                    print(end="  ")
            print()

def chess():
    n=int(input("please enter your integer side length(multiples of 4):"))
    for i in range(n):
            for j in range(n):
                if i==0 or j==0 or i==n-1 or j==n-1 or (j<=int(n/4) and int(n/4)<=i<=int(n/2)) or (j<=int(n/4) and i>=int(3*n/4)) or\
                        (int(n/2)<=j<=int(3*n/4) and int(n/4)<=i<=int(n/2)) or (int(n/2)<=j<=int(3*n/4) and i>=int(3*n/4)) or\
                        (int(n/2)>=j>=int(n/4) and i<=int(n/4)) or (int(n/2)>=j>=int(n/4) and int(3*n/4)>=i>=int(n/2)) or\
                    (n>=j>=int(3*n/4) and i<=int(n/4)) or (n>=j>=int(3*n/4) and int(3*n/4)>=i>=int(n/2)):
                    print(end=" *")
                else:
                    print(end="  ")
            print()




print("\n\n                 S H A P E     D R A W ")
print("                ----------------------- ")
print("These are your choice:\nsquare\t\tXsquare\t\trectangle\t\tunsymmetric_diamond\t\tsymmetric_diamond")
print("right_triangle\t\treverse_right_triangle\t\tbutterfly\t\twindow\t\tchess")
print("To Quit press Q.")
while True:
    shape=input("\n\nOK...\nNow, please enter the name of the shape you want to be drwan:")
    if shape=="Q":
        print("OK...See you.")
        break
    elif shape=="square":
        square()
    elif shape=="Xsquare":
        Xsquare()
    elif shape=="rectangle":
        rectangle()
    elif shape=="unsymmetric_diamond":
        unsymmetric_diamond()
    elif shape=="symmetric_diamond":
        symmetric_diamond()
    elif shape=="right_triangle":
        right_triangle()
    elif shape=="reverse_right_triangle":
        reverse_right_triangle()
    elif shape=="butterfly":
        butterfly()
    elif shape=="window":
        window()
    elif shape=="chess":
        chess()
