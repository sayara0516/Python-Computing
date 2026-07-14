# write.py

def write_to_file(data_dict):
    with open("products.txt", "w") as file:
        for pid, info in data_dict.items():
            line = f"{pid},{info['product_name']},{info['brand']},{info['quantity']},{info['cost_price']},{info['country']}\n"
            file.write(line)

def append_to_purchase_invoices(invoice_text):
    with open("purchase_invoices.txt", "a") as file:
        file.write(invoice_text + "\n" + "-"*60 + "\n")

def append_to_sales_invoices(invoice_text):
    with open("sales_invoices.txt", "a") as file:
        file.write(invoice_text + "\n" + "-"*60 + "\n")

def read_purchase_invoices():
    try:
        with open("purchase_invoices.txt", "r") as file:
            return file.read()
    except FileNotFoundError:
        return "No purchase invoices found."

def read_sales_invoices():
    try:
        with open("sales_invoices.txt", "r") as file:
            return file.read()
    except FileNotFoundError:
        return "No sales invoices found."
