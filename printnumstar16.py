# Write a program which accept one number from user and print that number of * on screen

def main():

    Num = int(input("Enter a number : "))
    print("Entered Number is :", Num)
    print("Printing that much starts for you : ")
#    i = 1                  #Method 1
#    while(i <= Num):
#        print("*", end = " ")
#        i += 1
    for i in range(1, Num+1):
        print("*", end = " ")



if __name__ == "__main__":
    main()