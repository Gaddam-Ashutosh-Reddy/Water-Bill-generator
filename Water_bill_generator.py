import pandas as pd
from openpyxl import load_workbook
import json , time

with open("database.json", "r") as f: 
    i = json.load(f)

flat_no = i["flat_numbers"] 
beginning_readings = i["beginning_readings"]
balance = i["balance"]
ending_readings = []

print("enter the ending readings separated by commas:")
for end in flat_no:
    e = float(input(f"Ending reading for flat {end}: "))
    ending_readings.append(e)

unit_price = float(input("enter the unit price: "))
month = input("enter the month: ")
year = input("enter the year: ")

unit_no = [unit_price] * len(flat_no)


# Calculating total units consumed
total_units = []
for b,e in zip(beginning_readings, ending_readings):
    # ensure numeric
    total_units.append(e - b)

#this calculates the amount per flat and round off
amount = []
for units, price in zip(total_units, unit_no):
    amt = round(units * unit_price)
    amount.append(amt)

# calculating total amount including balance
total_amt = []
for sep, bal in zip(amount, balance):
   
    total_amt.append(sep + bal)
   

# calculating totals of units of apt
total_unitsk = 0
for l in total_units:
    total_unitsk += l  

# calculating totals of amount of apt
total_amth = 0
for d in amount:
    total_amth += d 

# calculating totals of total amount of apt with balance
total_amtr = 0
for f in total_amt:
    total_amtr += f

total_units.append(total_unitsk)
amount.append(total_amth)
total_amt.append(total_amtr)
flat_no.append("Total")

# make DataFrame column lengths equal by appending placeholders for the total row
beginning_readings.append("")
ending_readings.append("")
unit_no.append("")
balance.append("")




# Creating a DataFrame and exporting to Excel
data = {
    
"flat no" :  flat_no,

"beggnig reading" : beginning_readings,

"ending reading" : ending_readings,

"Amount per unit" : unit_no,

"total units" : total_units,

"sep bills" : amount,

"balance" : balance,

"toatl amount" : total_amt

}

file = pd.DataFrame(data)

file_name = f"Water bill {month}_{year}.xlsx"
file.to_excel(file_name, index=False)

# Formatting the Excel file

wb = load_workbook(file_name)
ws = wb.active

#spacing and aligning
for column_cells in ws.columns:
    length = max(len(str(cell.value)) for cell in column_cells)
    col_letter = column_cells[0].column_letter
    ws.column_dimensions[col_letter].width = length + 2

wb.save(file_name)

#Cleaning up the lists by removing the totals row entries`
flat_no.remove("Total")
beginning_readings.remove("")
balance.remove("")

#exchange: write the new beginning readings (use original flat order)
i["beginning_readings"] = ending_readings
i["balance"] = total_amt
with open("database.json", "w") as f:
    json.dump(i, f, indent=4)


# Final touches and saving
print("Formatting the Excel table...")
time.sleep(2)
print("spacing")
time.sleep(1)
print("in 1..")
time.sleep(1)
print(f"✅ Excel table created successfully as '{file_name}' with formatted data!")
