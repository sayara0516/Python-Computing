from read import read_data_from_file
from operations import (
    display_products,
    restock_products,
    sell_products,
    generate_purchase_invoice,
    generate_sales_invoice,
    generate_unique_filename,  # moved from main.py to operations.py
    save_invoice, display_all_invoices
)
from write import write_to_file


def show_message():
    print("*************************************************************************")
    print("*                     WeCare Skin Product System                        *")
    print("*                                                                       *")
    print("*          Your Trusted Partner in Beauty and Wellness                  *")
    print("*                                                                       *")
    print("*      Location: Budhanilkantha, Kathmandu | Phone no: 9849654572       *")
    print("*************************************************************************")

def get_valid_name(entity):
    while True:
        fname = input("Enter the " + entity + " name: ")  # Use 'fname' to store user input
        print("Entered name: " + fname)
        
        # Check if the input contains any digits
        if any(char.isdigit() for char in fname):  # Check for digits in 'fname'
            print("Name should not contain numbers. Please enter a valid name.")
        else:
            return fname  # Return the valid name once it's checked

def main():
    show_message()

    while True:
        print("---------------------------------------------------------------------")
        print("*                      WeCare Menu                                  *")
        print("*  Given are the options for you to carry out the needed operations *")
        print("1. Buy")
        print("2. Sell")
        print("3. Exit")
        print("---------------------------------------------------------------------\n")

        try:
            choice = int(input("Enter the option to continue (1, 2 or 3): "))
        except:
            print("Invalid input. Please enter a number.")
            continue

        if choice == 1:
            data_dict = read_data_from_file()
            display_products(data_dict)
            display_all_invoices("purchase_invoices.txt")

            supplier_name = get_valid_name("supplier")

            all_restocked_items = []
            all_added_items = []
            total_amount = 0

            while True:
                restocked_items, added_items, amount = restock_products(data_dict)

                all_restocked_items.extend(restocked_items)
                all_added_items.extend(added_items)
                total_amount += amount

                cont = input("Would you like to restock/add another product? (yes/no): ").lower()
                if cont != 'yes':
                    break

            if all_restocked_items or all_added_items:
                invoice = generate_purchase_invoice(supplier_name, all_restocked_items, all_added_items, total_amount)
                filename = generate_unique_filename("purchase", supplier_name)
                save_invoice("purchase_invoices.txt", invoice, filename)

                print("\n--- Purchase Invoice ---")
                print(invoice)
            else:
                print("No products were restocked or added.")

            write_to_file(data_dict)

        elif choice == 2:
            data_dict = read_data_from_file()
            display_products(data_dict)
            display_all_invoices("sales_invoices.txt")

            customer_name = get_valid_name("customer")

            all_sold_items = []
            total = 0
            discount = 0

            while True:
                sold_items, subtotal, disc = sell_products(data_dict)
                all_sold_items.extend(sold_items)
                total += subtotal
                discount += disc

                cont = input("Would you like to sell another product? (yes/no): ").lower()
                if cont != 'yes':
                    break

            if all_sold_items:
                invoice = generate_sales_invoice(customer_name, all_sold_items, total, discount)
                filename = generate_unique_filename("sales", customer_name)
                save_invoice("sales_invoices.txt", invoice, filename)

                print("\n--- Sales Invoice ---")
                print(invoice)
            else:
                print("No items sold.")

            write_to_file(data_dict)

        elif choice == 3:
            print("Exiting... Thank you for using WeCare System.")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()
