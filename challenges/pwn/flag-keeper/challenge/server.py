doc = """
Welcome to flag keeper v2.1, keeping your CTF flags *very secure*. 
This app is developed by people who have no idea how cybersecurity works,
but she'll be alright I reckon! 
"""

changelog = """
v1.1 - Removed all encryption, we don't need it.
v1.2 - Exposed the service connectable using netcat, it's fine no one will find our IP.
v1.3 - The port on which we host our flagkeeping service is now announced to everyone.
v2.0 - Rewrote the whole thing using ChatGPT, AI is the future.
v2.1 - Screw it, we don't need a password, that's too complicated.
"""

print("Welcome to the great flag keeper. How can I help today?")
print("1 - Display documentation")
print("2 - Display changelog")
print("3 - Display flag")
print("4 - Exit")

while(True):
    answer = input()
    if answer == "1":
        print(doc)
    elif answer == "2":
        print(changelog)
    elif answer == "3":
        print("disorientation{th1s-is-a-very-s3cure-s3rvice}")
    elif answer == "4":
        print("Enjoy your day :)")
        break
    else:
        print("Unknown input.")
