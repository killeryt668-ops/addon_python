
def input_units():
    units = int(input("Enter units consumed: "))
    return units


def calculate_bill(units):
    bill = 0

    if units <= 100:
        bill = units * 5

    elif units <= 200:
        bill = (100 * 5) + (units - 100) * 7

    else:
        bill = (100 * 5) + (100 * 7) + (units - 200) * 10

    return bill


def generate_summary(units, bill):
    print("\n------ ELECTRICITY BILL SUMMARY ------")
    print("Units Consumed :", units)
    print("Total Bill Amount : ", bill)
    
units = input_units()
bill = calculate_bill(units)
generate_summary(units, bill)
