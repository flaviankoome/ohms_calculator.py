

while True:
    try:
        voltage = float(input("Enter voltage (V): "))
        resistance = float(input("Enter resistance (Ohms): "))

        if resistance == 0:
            print("Error: Resistance cannot be zero.")
        else:
            current = voltage / resistance
            power = voltage * current

            print("Current (A):", current)
            print("Power (W):", power)

    except ValueError:
        print("Error: Please enter valid numeric values.")

    choice = input("Do you want to perform another calculation? (yes/no): ").lower()
    if choice != "yes":
        print("Program ended.")
        break
