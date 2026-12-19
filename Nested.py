while True:
    amount = int(input("Enter amount: "))

    if amount <= 0:
        print("Invalid amount")
        continue

    notes = [100, 50, 20, 10, 5, 1]

    for note in notes:
        count = amount // note

        if count > 0:
            print(note, "x", count)
            amount = amount % note

    again = input("Next coustemer? yes/no: ")

    if again != "yes":
        break

    print("ATM Closed!")