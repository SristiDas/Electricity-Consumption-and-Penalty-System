units = float(input("Enter units consumed: "))
category = int(input("Enter customer category (1-Residential, 2-Commercial, 3-Industrial): "))
unpaid = float(input("Enter previous unpaid bill amount: "))

if units < 0:
    print("Invalid units")

elif unpaid < 0:
    print("Invalid unpaid bill amount")

else:

    if category == 1:
        print("Residential Customer")

        if units <= 100:
            bill = units * 3

        elif units <= 200:
            bill = (100 * 3) + (units - 100) * 5

        else:
            bill = (100 * 3) + (100 * 5) + (units - 200) * 8

    elif category == 2:
        print("Commercial Customer")

        if units <= 100:
            bill = units * 6

        elif units <= 200:
            bill = (100 * 6) + (units - 100) * 8

        else:
            bill = (100 * 6) + (100 * 8) + (units - 200) * 12

    elif category == 3:
        print("Industrial Customer")

        if units <= 100:
            bill = units * 8

        elif units <= 200:
            bill = (100 * 8) + (units - 100) * 10

        else:
            bill = (100 * 8) + (100 * 10) + (units - 200) * 15

    else:
        bill = 0
        print("Invalid customer category")

    if category >= 1 and category <= 3:

        penalty = 0

        if unpaid > 5000:
            penalty = bill * 0.10

        final_bill = bill + penalty

        surcharge = 0

        if final_bill > 10000:
            surcharge = 500

        final_bill = final_bill + surcharge

        print("Electricity bill:", bill)
        print("Penalty:", penalty)
        print("Surcharge:", surcharge)
        print("Final bill:", final_bill)

print()
