import Grades

def main():
    Marks = float(input("Enter marks : "))

    Result = Grades.ChkGrade(Marks)
    print("Grade is : ",Result)

if __name__ == "__main__":
    main()