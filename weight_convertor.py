# # --- Weight Converter ---
# 1. Kilograms to Pounds
# 2. Pounds to Kilograms
# Enter your choice (1 or 2): 1
# Enter weight in kilograms (kg): 70

# Result: 70.0 kg is equal to 154.32 lbs.

while True:
    print("1. Kilograms to Pounds\n2. Pounds to Kilograms")
    ques = input(" Enter your choice (1 or 2): ")
    if ques == "1":
            ques2 = int(input(" Enter weight in kilograms (kg): "))
            mathamtic_pound = ques2 * 2.20462
            print(f"Result: {ques2} is equal to {mathamtic_pound} lbs. ")
    elif ques == "2":
            ques2 = int(input(" Enter weight in pound (lbs): "))
            mathamtic_kilo = ques2 / 2.20462
            print(f"Result: {ques2} lbs is equal to {mathamtic_kilo} kg.")
    else:
            print("please choose between 1 or 2 as an integer numbers!")
