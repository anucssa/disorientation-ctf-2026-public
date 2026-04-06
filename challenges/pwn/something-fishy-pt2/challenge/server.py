


while True:
    command = input(">>> ")
    try:
        response = eval(command, {"__builtins__": {}}, {})
    except:
        response = "Unable to evaluate."

    print(response)
