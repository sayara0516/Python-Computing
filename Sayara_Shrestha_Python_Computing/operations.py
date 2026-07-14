from datetime import datetime

def display_products(data_dict):
    """
    Display all products in a formatted table.

    Args:
        data_dict (dict): Dictionary containing product details.
    """
    print("-" * 92)
    print("| ID  | Name                         | Brand          | Quantity | SP        | Country    |")
    print("-" * 92)
    for pid in data_dict:
        info = data_dict[pid]
        id_str = str(pid)
        name = info["product_name"]
        brand = info["brand"]
        quantity = str(info["quantity"])
        cost = "%.2f" % info["cost_price"]
        country = info["country"]

        # Formatting each field for alignment
        id_field = "| " + id_str + " " * (4 - len(id_str))
        name_field = "| " + name + " " * (29 - len(name))
        brand_field = "| " + brand + " " * (15 - len(brand))
        qty_field = "| " + quantity + " " * (9 - len(quantity))
        cost_field = "| " + cost + " " * (10 - len(cost))
        country_field = "| " + country + " " * (12 - len(country)) + "|"

        print(id_field + name_field + brand_field + qty_field + cost_field + country_field)
    print("-" * 92)


def restock_products(data_dict):
    """
    Restock existing products or add new products to inventory.

    Args:
        data_dict (dict): Dictionary containing current product data.

    Returns:
        tuple: (restocked_items, added_items, total_amount)
    """
    restocked_items = []
    added_items = []
    total_amount = 0

    action = input("Would you like to add a new product or restock an existing product? (Enter '1' for Add New or '2' for Restock): ")

    if action == '1':
        # Adding a new product
        try:
            product_id = int(input("Enter Product ID: "))
        except:
            print("Invalid Product ID. It must be a number.")
            return restocked_items, added_items, total_amount

        if product_id in data_dict:
            print("This product already exists. Please choose to restock instead.")
            return restocked_items, added_items, total_amount

        try:
            name = input("Enter product name: ")
            if any(char.isdigit() for char in name):
                print("Invalid product name. It must not contain digits.")
                return restocked_items, added_items, total_amount

            brand = input("Enter brand: ")
            quantity = int(input("Enter quantity: "))
            cost_price = float(input("Enter cost price: "))
            country = input("Enter country: ")
        except:
            print("Invalid input. Make sure all fields are entered correctly.")
            return restocked_items, added_items, total_amount

        # Add new product to inventory
        data_dict[product_id] = {
            "product_name": name,
            "brand": brand,
            "quantity": quantity,
            "cost_price": cost_price,
            "country": country
        }

        subtotal = quantity * (cost_price * 2)
        added_items.append({
            "product_id": product_id,
            "product_name": name,
            "brand": brand,
            "quantity": quantity,
            "selling_price": cost_price * 2,
            "subtotal": subtotal
        })
        total_amount += subtotal
        print("New product '" + name + "' added to the inventory!")

    elif action == '2':
        # Restocking an existing product
        try:
            product_id = int(input("Enter Product ID to restock: "))
        except:
            print("Invalid Product ID. It must be a number.")
            return restocked_items, added_items, total_amount

        if product_id in data_dict:
            try:
                qty = int(input("Enter quantity to restock: "))
                cost_price = float(input("Enter new cost price: "))
            except:
                print("Invalid input for quantity or cost price.")
                return restocked_items, added_items, total_amount

            data_dict[product_id]["quantity"] += qty
            data_dict[product_id]["cost_price"] = cost_price
            subtotal = qty * (cost_price * 2)

            restocked_items.append({
                "product_id": product_id,
                "product_name": data_dict[product_id]['product_name'],
                "brand": data_dict[product_id]['brand'],
                "quantity": qty,
                "selling_price": cost_price * 2,
                "subtotal": subtotal
            })

            total_amount += subtotal
            print("Restocked " + str(qty) + " units of " + data_dict[product_id]['product_name'] + "!")
        else:
            print("Product ID " + str(product_id) + " not found in inventory.")

    else:
        print("Invalid choice. Returning to menu.")
    return restocked_items, added_items, total_amount


def generate_purchase_invoice(supplier_name, restocked_items, added_items, total_amount):
    """
    Generates a formatted purchase invoice text.

    Args:
        supplier_name (str): Supplier's name.
        restocked_items (list): List of restocked product dicts.
        added_items (list): List of newly added product dicts.
        total_amount (float): Total amount spent.

    Returns:
        str: Formatted invoice string.
    """
    now = datetime.now()
    invoice = "Supplier: " + supplier_name + "\n"
    invoice += "Date: " + str(now) + "\n"
    invoice += "Purchased Items:\n"
    invoice += "-" * 80 + "\n"
    invoice += "ID  | Name                     | Qty  | Price     | Subtotal   \n"
    invoice += "-" * 80 + "\n"

    for item in restocked_items + added_items:
        # Format and align invoice rows
        pid = str(item["product_id"])
        name = item["product_name"]
        qty = str(item["quantity"])
        price = "%.1f" % item["selling_price"]
        subtotal = "%.1f" % item["subtotal"]

        pid = pid + " " * (4 - len(pid))
        name = name + " " * (25 - len(name))
        qty = qty + " " * (5 - len(qty))
        price = price + " " * (10 - len(price))
        subtotal = subtotal + " " * (10 - len(subtotal))

        invoice += pid + "| " + name + "| " + qty + "| " + price + "| " + subtotal + "\n"

    invoice += "-" * 80 + "\n"
    invoice += "Total Amount: " + str(total_amount)
    return invoice


def sell_products(data_dict):
    """
    Process the sale of products to a customer.

    Args:
        data_dict (dict): Product inventory dictionary.

    Returns:
        tuple: (sold_items, total_amount, discount)
    """
    sold_items = []
    total = 0
    discount = 0

    try:
        n = int(input("How many products is the customer buying? "))
    except:
        print("Invalid input. It must be a number.")
        return sold_items, total, discount

    for _ in range(n):
        try:
            product_id = int(input("Enter Product ID: "))
        except:
            print("Invalid Product ID. It must be a number.")
            continue

        if product_id <= 0:
            print("Product ID cannot be negative or zero.")
            continue

        if product_id not in data_dict:
            print("Product ID not found.")
            continue

        try:
            qty = int(input("Enter quantity: "))
        except:
            print("Invalid quantity. It must be a number.")
            continue

        stock = data_dict[product_id]['quantity']
        if qty > stock:
            print("Only " + str(stock) + " available. Skipping.")
            continue

        # Offer: Buy 3 get 1 free
        free_qty = qty // 3
        total_qty = qty + free_qty
        selling_price = data_dict[product_id]['cost_price'] * 2

        subtotal = qty * selling_price
        discount_value = free_qty * selling_price
        full = total_qty * selling_price

        total += subtotal
        discount += discount_value

        # Deduct total quantity from inventory
        data_dict[product_id]['quantity'] -= total_qty

        sold_items.append({
            "product_id": product_id,
            "product_name": data_dict[product_id]['product_name'],
            "brand": data_dict[product_id]['brand'],
            "paid_quantity": qty,
            "free_quantity": free_qty,
            "total_quantity": total_qty,
            "selling_price": selling_price,
            "full_amount": full,
            "discount": discount_value,
            "subtotal": subtotal
        })

    return sold_items, total, discount


def generate_sales_invoice(customer_name, sold_items, total, discount):
    """
    Generate a formatted invoice for sold items.

    Args:
        customer_name (str): Customer's name.
        sold_items (list): List of sold item dictionaries.
        total (float): Final amount to be paid.
        discount (float): Discount given.

    Returns:
        str: Invoice string.
    """
    now = datetime.now()
    invoice = "Customer: " + customer_name + "\n"
    invoice += "Date: " + str(now) + "\n"
    invoice += "Sold Items:\n"
    invoice += "-" * 100 + "\n"
    invoice += "ID  | Name                     | Paid | Free | Selling Price | Subtotal   \n"
    invoice += "-" * 100 + "\n"

    for item in sold_items:
        pid = str(item["product_id"])
        name = item["product_name"]
        paid = str(item["paid_quantity"])
        free = str(item["free_quantity"])
        selling_price = "%.1f" % item["selling_price"]
        subtotal = "%.1f" % item["subtotal"]

        pid = pid + " " * (4 - len(pid))
        name = name + " " * (25 - len(name))
        paid = paid + " " * (6 - len(paid))
        free = free + " " * (6 - len(free))
        price = selling_price + " " * (15 - len(selling_price))
        subtotal = subtotal + " " * (10 - len(subtotal))

        invoice += pid + "| " + name + "| " + paid + "| " + free + "| " + price + "| " + subtotal + "\n"

    invoice += "-" * 100 + "\n"
    invoice += "Total Before Discount: " + str(total + discount) + "\n"
    invoice += "Discount Given: " + str(discount) + "\n"
    invoice += "Total Amount to Pay: " + str(total)
    return invoice


def save_invoice(log_filename, invoice_text, individual_filename):
    """
    Save an invoice to a log file and an individual file.

    Args:
        log_filename (str): Name of the full invoice log file.
        invoice_text (str): Invoice content to save.
        individual_filename (str): Filename to save individual invoice.
    """
    with open(individual_filename, "w") as file:
        file.write(invoice_text + "\n" + "-" * 60 + "\n")
    with open(log_filename, "a") as file:
        file.write(invoice_text + "\n" + "-" * 60 + "\n")


def display_all_invoices(filename):
    """
    Display all saved invoices from a given file.

    Args:
        filename (str): Log file name containing invoices.
    """
    try:
        with open(filename, "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("No invoices found in " + filename)


def generate_unique_filename(prefix, name):
    """
    Generate a unique invoice filename using prefix, name, and current timestamp.

    Args:
        prefix (str): Type of invoice ("purchase" or "sales").
        name (str): Supplier or customer name.

    Returns:
        str: Unique filename string.
    """
    now = datetime.now()
    unique_value = str(now.minute) + str(now.second) + str(now.microsecond)
    return "invoice_" + prefix + "" + name + "" + unique_value + ".txt"
