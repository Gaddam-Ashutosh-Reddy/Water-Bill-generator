import time
import json

apartment_name = input("Enter the name of the apartment: ")
k = []
no_f = int(input("how many flats are there in the apartment?"))
print("Enter the flat numbers ")

for i in range(1,no_f+1): 
    flat = input(f"Enter flat number {i}: ").lower()
    k.append(flat)

# Creating a dictionary for beginning readings  
beggred = []   
print("Enter the beginning readings separated by commas:")
for flats in k:
    f = float(input(f"Beginning reading for flat {flats}: "))
    beggred.append(f)
    beginning_readings = beggred

ballist = []
while True:

    # Getting balance amounts from user
    balaces = input("enter the balance amount if zero enter  zero or no")


    #if all values are zero
    if balaces.lower() == "zero":
        
        balance = [0]*len(k)
        break

    # if it is not zero  
    elif balaces.lower() == "no":
        for bal in k:
            balan = float(input(f"Enter balance for flat {bal}: "))
            ballist.append(balan)
            balance = ballist
        
        break
        # Assigning the balance amounts to the database

    #else something is wrong
    else:
        print("Invalid input for balance. Please enter 'all zero' or 'no'.")

data = {
    "apartment_name": apartment_name,  
    "flat_numbers": k,
    "beginning_readings": beginning_readings,
    "balance": balance
}

with open("database.json", "w") as f:
    json.dump(data, f)


time.sleep(1)
print("Saving your beginning readings and balance... ")
time.sleep(1)
#signify successful saving of data
print("✅   your beginning readings and balance are saved successfully.")    
    
    
