def ChkGrade(Marks):
    if(Marks >= 75):
        return "Distinction"
    elif(Marks >= 60):
        return "First Class"
    elif(Marks >= 50):
        return "Second Class"
    else:
        return "Fail"