s=input("Enter input: ")
while(s):
    if s=="bye":
        print("bye")
        break
    elif s=="library":
        print("Bot: The library is open from 8.30 AM to 6 PM, monday to saturday")
        break
    elif s=="bus":
        print("Bot: Apply for a bus pass at the transport office")
        break
    else:
        print("Bot: I don't know.please contact at office")
        break