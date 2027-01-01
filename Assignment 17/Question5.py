import Server5

def main():
    No = int(input("Enter number : "))

    Result = Server5.ChkPrime(No)

    if(Result == True):
        print("It is Prime Number")
    else:
        print("It is Not Prime Number")

if __name__ == "__main__":
    main()