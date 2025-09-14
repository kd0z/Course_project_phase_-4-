#********************************************************
# Name: [kogee dozier]
# Class: [CIS261]
# Lab: lab invoice line item calculator
#!/usr/bin/env python3

def get_price():
    """Get and validate a price from user input"""
    while True:
        try:
            price = float(input("Enter price: "))
            if price <= 0:
                print("Price must be greater than 0.")
            else:
                return price
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_quantity():
    """Get and validate a quantity from user input"""
    while True:
        try:
            qty = int(input("Enter quantity: "))
            if qty <= 0:
                print("Quantity must be greater than 0.")
            else:
                return qty
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def main():
    print("The Invoice Line Item Calculator\n")

    while True:
        # Get inputs
        price = get_price()
        quantity = get_quantity()

        # Calculate total
        total = price * quantity

        # Display results
        print(f"PRICE:    {price:.2f}")
        print(f"QUANTITY: {quantity}")
        print(f"TOTAL:    {total:.2f}\n")

        # Ask user if they want to continue
        again = input("Enter another line item? (y/n): ").strip().lower()
        if again != "y":
            break

    print("\nBye!")


if __name__ == "__main__":
    main()