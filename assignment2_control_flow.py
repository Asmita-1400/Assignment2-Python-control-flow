# Task 1: Discount Rules

order_input = input("Enter order amount: ")

# Check if input is numeric
if order_input.isdigit():
    order_amount = int(order_input)

    # Apply discount rules
    if order_amount >= 2000:
        discount = 15
    elif order_amount >= 1500:
        discount = 10
    elif order_amount >= 1000:
        discount = 7
    else:
        discount = 0

    discount_amount = order_amount * discount / 100
    subtotal = order_amount - discount_amount

    # Optional: Add 5% tax
    tax = subtotal * 0.05
    final_total = subtotal + tax

    print("Order Amount:", order_amount)
    print("Discount %:", discount)
    print("Discount Amount:", discount_amount)
    print("Subtotal after discount:", subtotal)
    print("Tax (5%):", tax)
    print("Final Total:", final_total)

else:
    print("Error: Please enter a valid numeric amount.")
    
    
#-------------------------------------    
# Task 2: Process Multiple Orders
#-------------------------------------


orders = [1200, 2500, 800, 1750, 3000]
total_revenue = 0
discounted_orders = 0

print("Order  |  Discount%  |  Final Amount")
print("--------------------------------------")

for order_amount in orders:

    if order_amount >= 2000:
        discount = 15
    elif order_amount >= 1500:
        discount = 10
    elif order_amount >= 1000:
        discount = 7
    else:
        discount = 0

    discount_amount = order_amount * discount / 100
    final_amount = order_amount - discount_amount

    if discount > 0:
        discounted_orders += 1

    total_revenue += final_amount

    print(order_amount, "   |   ", discount, "%   |   ", final_amount)

print("--------------------------------------")
print("Total Revenue after discounts:", total_revenue)
print("Number of discounted orders:", discounted_orders)


#---------------------------
# Task 3: User Menu
#--------------------------


orders = []

while True:
    print("\nMenu:")
    print("1 - Add order amount")
    print("2 - Show all orders and totals")
    print("q - Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount_input = input("Enter order amount: ")

        if amount_input.isdigit():
            orders.append(int(amount_input))
            print("Order added.")
        else:
            print("Invalid amount.")
            continue

    elif choice == "2":
        total = 0
        print("\nOrder  |  Discount%  |  Final Amount")
        print("--------------------------------------")

        for order_amount in orders:

            if order_amount >= 2000:
                discount = 15
            elif order_amount >= 1500:
                discount = 10
            elif order_amount >= 1000:
                discount = 7
            else:
                discount = 0

            discount_amount = order_amount * discount / 100
            final_amount = order_amount - discount_amount
            total += final_amount

            print(order_amount, "   |   ", discount, "%   |   ", final_amount)

        print("--------------------------------------")
        print("Total Revenue:", total)

    elif choice == "q":
        print("Exiting program.")
        break

    else:
        print("Invalid choice. Try again.")
        continue
    
#------------------------------------------
# Task 4: Loop Control with Conditions
#------------------------------------------
daily = [200, 150, 0, 400, 50, -1, 300]
total_sales = 0

for sale in daily:

    if sale == -1:
        print("Corrupted data found. Stopping processing.")
        break

    if sale == 0:
        print("No sales today. Skipping.")
        continue

    total_sales += sale
    print("Added:", sale, "| Running Total:", total_sales)

print("Final Total Sales:", total_sales)