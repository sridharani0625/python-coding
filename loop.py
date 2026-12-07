str=input("Enter the input")
while str:
    if str.lower()=="bye":
        print("good bye")
        break
    else:
        print(str)
        str=input("Enter the input :")
