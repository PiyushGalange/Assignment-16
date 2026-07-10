# Write a program which accepts number from user and check that number is positive, negative or Zero

def main():

    Num = int(input("Enter a number :"))
    print("Entered Number is :", Num)

    if(Num < 0):
        print("Negative")
    elif(Num > 0):
        print("Positive")
    else:  
        print("Zero")
    


if __name__ == "__main__":
    main()