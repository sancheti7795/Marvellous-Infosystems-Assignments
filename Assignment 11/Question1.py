def IsPrime(No):
    for i in range(2,No,1):
        if(No % i == 0):
            return False

    return True

def main():
    No = int(input("Enter a number : "))

    Result = IsPrime(No)

    if(Result):
        print("Prime number")
    else:
        print("Not a prime number")

if __name__ == "__main__":
    main()