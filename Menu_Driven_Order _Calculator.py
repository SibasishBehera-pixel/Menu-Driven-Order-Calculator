# ==================== USER MENU ====================

# Create an empty list to store order amounts
list_1 = []


# Keep displaying the menu until the user chooses to exit
while True:

    # Ask the user to enter a menu choice
    opt = input("Enter your choice 1 / 2 / q : ")


    # ==================== ADD ORDER ====================

    # Option 1: Add a new order amount to the list
    if opt == "1":

        # Get the order amount from the user
        order_amount = int(input("Enter order amount : "))

        # Add the order amount to the list
        list_1.append(order_amount)

        print("Order added!")


    # ==================== CALCULATE TOTAL ====================

    # Option 2: Calculate the total after applying discounts
    elif opt == "2":

        # Check if the list is empty
        if len(list_1) == 0:
            print("List is empty")
            continue


        # Display all stored order amounts
        print(list_1)


        # Variable to store the total amount after discounts
        total = 0


        # Loop through each order amount
        for item in list_1:

            # Apply a 15% discount for orders of 2000 or more
            if item >= 2000:
                discount_percent = 15
                discount_amount = item * 0.15

            # Apply a 10% discount for orders between 1500 and 1999
            elif item >= 1500:
                discount_percent = 10
                discount_amount = item * 0.10

            # Apply a 7% discount for orders between 1000 and 1499
            elif item >= 1000:
                discount_percent = 7
                discount_amount = item * 0.07

            # No discount for orders below 1000
            else:
                discount_percent = 0
                discount_amount = 0


            # Add the discounted amount to the total
            total += item - discount_amount


        # Display the total amount after applying discounts
        print(f"Total after discount : {total}")


    # ==================== EXIT ====================

    # Option 'q': Exit the program
    elif opt == "q":
        print("Exiting...............")
        break


    # ==================== INVALID CHOICE ====================

    # Handle any choice other than 1, 2, or q
    else:
        print("Invalid choice")