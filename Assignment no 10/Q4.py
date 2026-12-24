#Write a program which accepts one number and prints all even numbers till that number.

def DisplayEven(No):
    for i in range(2, No + 1, 2):
        print(i, end=" ")

def main():
    No = int(input("enter number:"))
    DisplayEven(No)


if __name__ == "__main__":
    main()


#Output
#enter number:10
#2 4 6 8 10