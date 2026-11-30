max_trails = 3
trails = 0
while trails < max_trails:
        temp = float(input("enter your tempurater: "))
        unit = input("choose between(c/f): ").strip().lower()
        if unit == "c":
            mathf = round((9*temp)/5+32,1)
            print(f"your temp in fahrenheit is: {mathf}")
        elif unit == "f":
            mathc = round((temp-32)*5/9,1)
            print(f"your temp in Celsius is: {mathc}")
        else:
            print(f"{unit}this is invalid unit of measurement")
            trails+=1
        if trails> max_trails:
            print("your trails is done")
            break