def count(No):
    cnt = 0
    for i in range(len(str(No))):
        cnt = cnt + 1
    print(cnt)    

def main():
    No = int(input("enter number:"))
    count(No)

if __name__ == "__main__":
    main()        


#output
# enter number:7521
# 4   