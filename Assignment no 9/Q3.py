#Write a program which accepts one number and prints square of that number.

def Square(No):
    Ans = No * No
    print("Square is:",Ans)

def main():
    Value = int(input("Enter number:"))
    Square(Value)

if __name__ == "__main__":
    main()        


#output
# Enter number:5
#Square is :25

