print("--- Bill & Tip Calculator ---")

# Gather inputs
bill = float(input("What was the total bill? $"))
tip_percent = int(input("What percentage tip would you like to give? 10, 12, or 15? "))
people = int(input("How many people are splitting the bill? "))

# Perform calculations
tip_amount = bill * (tip_percent / 100)
total_bill = bill + tip_amount
cost_per_person = total_bill / people

# Output formatted results
print(f"\nTotal tip: ${tip_amount:.2f}")
print(f"Total bill with tip: ${total_bill:.2f}")
print(f"Each person should pay: ${cost_per_person:.2f}")