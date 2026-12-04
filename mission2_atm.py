balance = 25000
CORRECT_PIN = "1234"
MAX_TRIES = 3
MAX_LIMIT = 20000

tries = 0
pin_ok = False

while tries < MAX_TRIES:
    pin = input("Enter your PIN: ")
    if pin == CORRECT_PIN:
        pin_ok = True
        break
    tries += 1
    left = MAX_TRIES - tries
    if left > 0:
        print(f"Wrong PIN! {left} attempt(s) left.")

if not pin_ok:
    print("Your card has been blocked 🔒")
    exit()

print("✅ PIN correct, welcome!")


while True:
    cancelled = False

    while True:
        amount = int(input(f"\nHow much would you like to withdraw? (Balance ৳ {balance:,}, enter 0 to cancel): "))

        if amount == 0:
            print("Transaction cancelled.")
            cancelled = True
            break
        elif amount < 0 or amount % 500 != 0:
            print("Please enter a multiple of ৳ 500")
        elif amount > MAX_LIMIT:
            print(f"Maximum ৳{MAX_LIMIT:,} per transaction")
        elif amount > balance:
            print("Insufficient balance")
        else:
            break 

    if cancelled:
        break

    notes_1000 = amount // 1000
    notes_500 = (amount % 1000) // 500
    balance -= amount

    print("\n------ Receipt ------")
    print(f"Withdrawn      : ৳ {amount:,}")
    print(f"৳1000 notes    : {notes_1000}")
    print(f"৳500 notes     : {notes_500}")
    print(f"Remaining balance: ৳ {balance:,}")
    print("---------------------")

    again = input("Would you like another transaction? (y/n): ")
    if again.lower() != "y":
        print("Thank you! 🙏")
        break