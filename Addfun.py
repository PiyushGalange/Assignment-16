# Write a program which contain one function name as Add() which accepts two numbers from user and returns addition of that two numbers

def Add(Num1, Num2):

    return Num1 + Num2


def main():

    No1 = int(input("Enter first num : "))
    No2 = int(input("Enter second num : "))
    Ret =  Add(No1, No2)
    print("Addition of number is : ", Ret)


if __name__ == "__main__":
    main()