import Server4

def main():
    Data = []

    Size = int(input("Enter the number of elements : "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Input data : ",Data)

    No = int(input("Enter element to search : "))

    Result = Server4.Frequency(Data,No)

    print("Frequency is : ",Result)

if __name__ == "__main__":
    main()