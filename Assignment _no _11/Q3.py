#Write a program which accepts one number and prints sum of digits.


def sum(No):
    Ans = 0
    for i in range(len(str(No))):
        Ans = Ans + int(str(No)[i])
    print(Ans)

def main():
    No = int(input("enter number:"))
    sum(No)

if __name__ == "__main__":
    main() 


#Output
#enter number :123
#6