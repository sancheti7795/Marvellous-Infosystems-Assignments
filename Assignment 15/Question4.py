from functools import reduce
import Common

def main():
    Data = []
    Size = int(input("Enter the number of elements : "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("Input data : ",Data)

    Ans = reduce(Common.Addition,Data)
    print("Addition is : ",Ans)

if __name__ == "__main__":
    main()