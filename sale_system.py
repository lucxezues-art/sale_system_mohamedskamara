# =========================================================
# SMALL BUSINESS SALES CALCULATOR SYSTEM
# Course: Principles of Structured Programming (PROG103)
# =========================================================

# Global variable to store total sales
total_sales = 0


# =========================================================
# FUNCTION: calculate_sale()
# Purpose: Calculates subtotal, discount and final total
# =========================================================
def calculate_sale(quantity, price):

    # Calculate subtotal
    subtotal = quantity * price

    # Apply discount if subtotal is 100 or more
    if subtotal >= 100:
        discount = subtotal * 0.10
    else:
        discount = 0

    # Calculate final total
    final_total = subtotal - discount

    return subtotal, discount, final_total


# =========================================================
# FUNCTION: display_receipt()
# Purpose: Displays customer receipt
# =========================================================
def display_receipt(product, quantity, price,
                    subtotal, discount, final_total):

    print("\n===================================")
    print("         SALES RECEIPT")
    print("===================================")

    print("Product Name : ", product)
    print("Quantity     : ", quantity)
    print("Price        : ", price)

    print("-----------------------------------")

    print("Subtotal     : ", subtotal)
    print("Discount     : ", discount)
    print("Final Total  : ", final_total)

    print("===================================\n")


# =========================================================
# MAIN PROGRAM
# =========================================================
while True:

    print("===================================")
    print(" SMALL BUSINESS SALES SYSTEM ")
    print("===================================")
    print("1. Add Sale")
    print("2. Exit")
    print("===================================")

    choice = input("Enter your choice: ")

    # =====================================================
    # OPTION 1: ADD SALE
    # =====================================================
    if choice == "1":

        # -------------------------------------------------
        # Validate Product Name
        # Product name must contain letters only
        # -------------------------------------------------
        while True:

            product = input("Enter product name: ")

            # Check if product name contains only alphabets
            if product.replace(" ", "").isalpha():
                break
            else:
                print("Invalid product name.")
                print("Product name should contain letters only.\n")

        # -------------------------------------------------
        # Validate Quantity
        # Quantity must be a positive whole number
        # -------------------------------------------------
        while True:

            quantity_input = input("Enter quantity: ")

            if quantity_input.isdigit():

                quantity = int(quantity_input)

                if quantity > 0:
                    break
                else:
                    print("Quantity must be greater than 0.\n")

            else:
                print("Invalid quantity.")
                print("Please enter numbers only.\n")

        # -------------------------------------------------
        # Validate Price
        # Price must be a positive number
        # -------------------------------------------------
        while True:

            price_input = input("Enter product price: ")

            try:
                price = float(price_input)

                if price > 0:
                    break
                else:
                    print("Price must be greater than 0.\n")

            except ValueError:
                print("Invalid price.")
                print("Please enter a valid number.\n")

        # -------------------------------------------------
        # Calculate Sale
        # -------------------------------------------------
        subtotal, discount, final_total = calculate_sale(
            quantity,
            price
        )

        # Add final total to total sales
        total_sales += final_total

        # Display receipt
        display_receipt(
            product,
            quantity,
            price,
            subtotal,
            discount,
            final_total
        )

    # =====================================================
    # OPTION 2: EXIT PROGRAM
    # =====================================================
    elif choice == "2":

        print("\n===================================")
        print("TOTAL SALES FOR TODAY:", total_sales)
        print("Thank you for using the system.")
        print("===================================")

        break

    # =====================================================
    # INVALID MENU CHOICE
    # =====================================================
    else:
        print("\nInvalid choice.")
        print("Please enter 1 or 2.\n")