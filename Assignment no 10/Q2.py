#Write a program which accepts one number and prints sum of first natural numbers.

def sum(N):
    Ans = 0
    for i in range(1, N+1):
        Ans = Ans + i
    return Ans
      
def main():
    No = int(input("enter number:"))
    print("sum is:", sum(No))
    
if __name__ == "__main__":
    main()



#Output
# enter number:5
# sum is:15
   