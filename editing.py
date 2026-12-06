import json,time

with open("database.json","r") as f:
    db = json.load(f)

flat_numbers = db["flat_numbers"]
beginning_readings = db["beginning_readings"]
balance = db["balance"]
while True:
    print("If you want to edit the balance amounts,begging units,amount\n.")
    for i,z in zip(flat_numbers,beginning_readings):
        print(f"begg value:\n{i} : {z}")
    for j,k in zip(flat_numbers,balance):
        print(f"balance amount:\n{j} : {k}")
    
    edit_choice = input("Which one do you want to edit? (balance/beginning): ").lower()

    if edit_choice == "balance":
        flat,summ = input("Enter the flat number whose balance you want to edit: like G1 : 12 ").split(":") 
        flat,summ = flat.strip(), summ.strip()
        balance[flat.lower()] = float(summ)
        break
    
    elif edit_choice == "beginning":
        flat,summ = input("Enter the flat number whose beginning reading you want to edit: like G1 : 12 ").split(":") 
        flat,summ = flat.strip(), summ.strip()
        beginning_readings[flat.lower()] = int(summ)
        break
    else:
        print("Invalid choice.restart from the first.") 