import Server3

def main():
    Data = []

    Size = int(input("Enter the number of elements : "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Input data : ",Data)

    Result = Server3.Minimum(Data)

    print("Minimum number is : ",Result)

if __name__ == "__main__":
    main()