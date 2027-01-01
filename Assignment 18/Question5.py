import Server5

def ListPrime(Data):
    Sum = 0

    for i in Data:
        Result = Server5.ChkPrime(i)

        if(Result == True):
            Sum = Sum + i

    return Sum

def main():
    Data = []

    Size = int(input("Enter the number of elements : "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Input data : ",Data)

    Result = ListPrime(Data)

    print("Addition of prime numbers is : ",Result)

if __name__ == "__main__":
    main()