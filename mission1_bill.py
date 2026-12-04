RATE1, RATE2, RATE3, RATE4 = 5, 7, 8, 10
DEMAND_CHARGE = 50
VAT_RATE = 0.05

name = input("Customer name: ")
units = int(input("Total units: "))

if units < 0:
    print("Units cannot be negative")
else:
    s1 = s2 = s3 = s4 = 0

    if units <= 75:
        s1 = units
    elif units <= 200:
        s1 = 75
        s2 = units - 75
    elif units <= 300:
        s1 = 75
        s2 = 125
        s3 = units - 200
    else:
        s1 = 75
        s2 = 125
        s3 = 100
        s4 = units - 300

    c1 = s1 * RATE1
    c2 = s2 * RATE2
    c3 = s3 * RATE3
    c4 = s4 * RATE4

    energy_cost = c1 + c2 + c3 + c4
    subtotal = energy_cost + DEMAND_CHARGE
    vat = subtotal * VAT_RATE
    total = subtotal + vat

    print("\n" + "=" * 36)
    print("        ELECTRICITY BILL RECEIPT")
    print("=" * 36)
    print(f"Customer: {name}")
    print(f"Total units: {units}")
    print("-" * 36)

    if s1 > 0:
        print(f"Units 1-75: {s1} x {RATE1} = ৳ {c1}")
    if s2 > 0:
        print(f"Units 76-200: {s2} x {RATE2} = ৳ {c2}")
    if s3 > 0:
        print(f"Units 201-300: {s3} x {RATE3} = ৳ {c3}")
    if s4 > 0:
        print(f"Units 300+: {s4} x {RATE4} = ৳ {c4}")

    print("-" * 36)
    print(f"Energy cost:   ৳ {energy_cost:.2f}")
    print(f"Demand charge: ৳ {DEMAND_CHARGE:.2f}")
    print(f"VAT (5%):      ৳ {vat:.2f}")
    print("=" * 36)
    print(f"Total bill:    ৳ {total:.2f}")
    print("=" * 36)