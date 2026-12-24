#Writa a program which accepts one number and prints its factors.

def factors(No):
    for i in range(1, No+1):
        if(No % i == 0):
            print(i, end = " ")

def main():
    No = int(input("enter number:"))
    factors(No)

if __name__ == "__main__":
    main()                


#Output
#enter number:12
#1 2 3 4 6 12