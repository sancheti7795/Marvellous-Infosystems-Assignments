def Minimum(Data):
    Min = Data[0]

    for i in Data:
        if(i < Min):
            Min = i

    return Min