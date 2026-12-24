#Write a program which accepts one number and prints multiplication table of that number.


def Display(No):
    for i in range(1,11):
        print(No * i, end = " ")

def main():
    Value = int(input("Enter number:"))
    Display(Value)

if __name__ == "__main__":
    main()

#Output
#enter number:4
#4 8 12 16 20 24 28 32 36 40

