import NumberReverse

def main():
    No = int(input("Enter number : "))

    Ans = NumberReverse.Display(No)

    for i in Ans:
        print(i,end=" ")

if __name__ == "__main__":
    main()