# read.py

def read_data_from_file():
    data_dict = {}

    try:
        with open("products.txt", "r") as file:
            for line in file:
                try:
                    # Replace newlines and unwanted spaces manually
                    line = line.replace("\n", "")  # Remove newline characters
                    line = line.replace("  ", " ")  # Replace multiple spaces with a single space (adjust if needed)
                    
                    product_info = line.split(",")  # Split by comma

                    # Extract the data
                    product_id = int(product_info[0])
                    product_name = product_info[1]
                    brand = product_info[2]
                    quantity = int(product_info[3])
                    cost_price = float(product_info[4])
                    country = product_info[5]

                    # Store in dictionary
                    data_dict[product_id] = {
                        "product_name": product_name,
                        "brand": brand,
                        "quantity": quantity,
                        "cost_price": cost_price,
                        "country": country
                    }
                except Exception as e:
                    print(f"Warning: One line in your file is not correct and was skipped. Error: {e}")
    except FileNotFoundError:
        print("Error: The file 'products.txt' was not found")

    return data_dict
