# 1. Function banana
def calculate_delivery(weight, distance, is_fragile):
    fee = 10.00  # Base Rate
    # 3. Surcharge condition
    if distance > 10 or is_fragile == "yes":
        fee += 5.00
    return fee

# 2. While loop lagana
while True:
    name = input("Enter Name (or 'stop' to exit): ")
    if name.lower() == "stop":
        break

    # Inputs lena sahi data types ke sath
    weight = float(input("Enter Weight (kg): "))
    distance = int(input("Enter Distance (km): "))
    is_fragile = input("Is it fragile? (yes/no): ").lower()

    # Function call karna
    final_bill = calculate_delivery(weight, distance, is_fragile)

    # 4. Final bill print karna
    print(f"Customer: {name} | Total Fee: ${final_bill}\n")
  
