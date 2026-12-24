#Write a program which accepts one number and prints cube of that number.

def cube(No):
    Ans = No * No * No
    print("cube is:",Ans)




def main():
    Value = int(input("enetr number:"))
    cube(Value)


if __name__ == "__main__":
    main()


#output
#enter number : 3
#cube is : 27
