    
while True:
    switch = input("Is the switch on or off? ") 
    if switch not in ["on", "off"]:
        print("Please enter 'on' or 'off'!") 
        continue 

    elif switch == "off":
            print("Access denied.") 
            break 

    elif switch == "on": 
        pin = input("Enter a pin number: ")
        password = input("Enter a password: ")

        if pin == "7890" or password == "pass123":
            print("Access allowed") 
            break 
        else:
            print("Access denied") 
            break 

    