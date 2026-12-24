#Write a program which accepts one number and prints factorial of that number.

def factorial(N):
    Ans = 1
    for i in range(1, N+1):
        Ans = Ans * i
    return Ans

def main():
    No = int(input("enter number:"))
    print("factorial is:", factorial(No))
    
if __name__ == "__main__":
    main()

#Output
#enter number:5
#Factorial is:120

