import Question1

def main():
    Char = input("Enter character : ")

    Result = Question1.ChkVowel(Char)

    if(Result):
        print("Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()