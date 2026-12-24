#Write a program which accepts one number and prints all odd numbers till that number.

def DisplayOdd(N):
    for i in range(1, N +1, 2):
        print(i, end = " ")


def main():
    No = int(input("enter number:"))
    DisplayOdd(No)

if __name__ == "__main__":
    main()

#Output
# enter number:10
# 1 3 5 7 9    