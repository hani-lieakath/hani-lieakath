correct_pin = 1234
balance = 10000
attempts = 0
verified = False

while attempts < 3:
    pin = int(input("Enter PIN: "))
    if pin == correct_pin:
        verified = True
        break
    else:
        attempts = attempts + 1
        print(f"Wrong PIN. Attempts left: {3 - attempts}")

if verified == False:
    print("Card blocked after 3 wrong attempts")
else:
    print("PIN verified")
    while True:
        amount = int(input("Enter amount to withdraw (0 to exit): "))
        if amount == 0:
            break
        elif amount > balance:
            print("Insufficient balance")
        else:
            balance = balance - amount
            print(f"Please collect cash. Balance: Rs. {balance}")
    print(f"Thank you. Final balance: Rs. {balance}")