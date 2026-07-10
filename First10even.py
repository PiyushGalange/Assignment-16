# Write a programm which prints first 10 even number on screen
# Write a programm which prints first 10 even number on screen

def main():
    print("First 10 Even numbers are :")
#   i = 2
#  while(i <= 20):
#        print(i)
#        i += 2

    i = 1

    while(i <= 20):
        if (i % 2 == 0):
            print(i, end = " ")
        i = i+1


if __name__ == "__main__":
    main()