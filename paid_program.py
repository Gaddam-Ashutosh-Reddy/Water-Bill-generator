import time
import json

while True:
    print("this is a paying  program")
    flat_no = input("enter your flat number: ").lower()
    amount = float(input("enter the amount you want to pay: "))

    with open("database.json", "w") as f:
        data = json.load(f)

    balance = data["balance"]
    flat    = data["flat_numbers"]
    flatlen = flat[flat_no] 
    current_balance = balance[flatlen]
    current_balance -= amount
    balance[flatlen] = current_balance
    data["balance"] = balance
    with open("database.json", "w") as f:
        json.dump(data, f)
    print("Updating your balance...")
    for i in range(3,0,-1):
        time.sleep(1)
        print(f"in {i}.....")
    
    print("Your payment was successful!")
    a = input("do you want to make another payment? (yes/no): ").lower()
    if a != "yes":
        break
    else:
        print("Restarting payment program...")
        time.sleep(1)
       