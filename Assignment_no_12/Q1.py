#Writa a program which accepts one character and checks whether it is vowel or consonant.


def CheckVowel(No):
    if (No == 'a' or No == 'e' or No == 'i' or No == 'o' or No == 'u'):
        print("Vowel")
    else:
        print("Consonant")

def main():
    No = input("enter character:")
    CheckVowel(No)  

if __name__ == "__main__":
    main()  


#Output
# enter character : a
# Vowel                