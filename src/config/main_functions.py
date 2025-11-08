# ||||||||||||||||||||||||||||||||||||||||||||||
#                  MAIN FUNCTIONS
# ||||||||||||||||||||||||||||||||||||||||||||||

from src.logic import Logic_system
from src.logic import db_handler
lgc=Logic_system()

# ADD FUNCTIONS
# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
def add_supplier():
    while True:
        try: 
            name = input("enter name: ")
            county= input("enter country: ")
            data_dict = {"name": name, "country": county}
            supplier = lgc.add_supplier(data_dict)
            print(
                f"\n"
                f"suppplier with ID: {supplier['supplier_id']}\n"
                f"        name: {supplier['name']}\n" 
                f"        country: {supplier['country']}\n"
                f"        is ADDED to Database"
                f"\n")
            break
        except Exception as e: 
            print(f"wrong input as :{e}, reenter: ")

def add_product():
    while True:
        try: 
            suppliers = lgc.show_suppliers()
            if not suppliers:
                print("Cannot create product without created supplier")
                break
            name = input("enter name: ")
            category = input("enter category: ")
            unit_price = int(input("enter unit price: "))
            show_suppliers()
            supplier_id = int(input("enter supplier_id: "))
            data_dict = {"name": name, "category": category, "unit_price": unit_price, "supplier_id": supplier_id}
            product = lgc.add_product(data_dict)
            print(
                f"\n"
                f"product with ID: {product['product_id']}\n"
                f"        name: {product['name']}\n" 
                f"        category: {product['category']}\n"
                f"        unit price: {product['unit_price']}\n"
                f"        is ADDED to Database"
                f"\n")
            break
        except Exception as e: 
            print(f"wrong input as :{e}, reenter: ")   
    
def add_product_to_warehouse():
    while True:
        try: 
            products = lgc.show_products()
            warehouse = lgc.show_warehouses()
            if not products or not warehouse:
                print(" !!! Cannot insert product to warehouse, create product or warehouse !!!")
                break
            show_products()
            product_id = int(input("select product ID: "))
            print("- - - - - - - - - - - - -")
            show_warehouses()
            warehouse_id = int(input("select warehouse ID: "))
            data_dict = {"product_id": product_id, "warehouse_id": warehouse_id}
            product_to_warehouse = lgc.add_product_to_warehouse(data_dict)
            if product_to_warehouse is None:
                break
            print(
                f"\n"
                f"product with ID: {product_to_warehouse['product_id']}\n" 
                f"added to warehouse with ID: {product_to_warehouse['warehouse_id']}")
            break
        except Exception as e: 
            print(f"Error is : {e}")
            break
            


def add_warehouse():
    while True:
        try: 
            name = input("enter name: ")
            capacity = int(input("enter capacity: "))
            print(f"CAPACITY IS: {capacity}")
            data_dict = {"name": name, "capacity": capacity}
            warehouse = lgc.add_warehouse(data_dict)
            print(
                f"\n"
                f"warehouse with ID: {warehouse['warehouse_id']}\n"
                f"        name: {warehouse['name']}\n" 
                f"        capacity: {warehouse['capacity']}\n"
                f"        is ADDED to Database"
                f"\n")
            break
        except Exception as e: 
            print(f"wrong input as :{e}, reenter: ")

# SHOW FUNCTIONS
# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
def show_suppliers():
    print("List Of Suppliers:")
    suppliers = lgc.show_suppliers()
    if not suppliers:
        print("\nNo record in Database\n")
        return None
    for supplier in suppliers:
        print(
            f"\n"
            f"supplier ID: {supplier['supplier_id']}\n"
            f"        name: {supplier['name']}\n"
            f"        contry: {supplier['country']}")
    return suppliers

def show_products():
    print("List Of Products:")
    products = lgc.show_products()
    if not products:
        print("\nNo record in Database\n")
        return None
    for product in products:
        print(
            f"\n"
            f"product ID: {product['product_id']}\n"
            f"        name: {product['name']}\n"
            f"        category: {product['category']}\n"
            f"        unit_price: {product['unit_price']}")
    return products

def show_warehouses():
    print("List Of Warehouses:")
    warehouses = lgc.show_warehouses()
    if not warehouses:
        print("\nNo record in Database\n")
        return None
    else:
        for warehouse in warehouses:
            print(
                f"\n"
                f"warehouse ID: {warehouse['warehouse_id']}\n"
                f"        name: {warehouse['name']}\n"
                f"        capacity: {warehouse['capacity']}")
            print("    products:")
            if warehouse["products"]:
                for product in warehouse["products"].split(', '):
                    print(f"             - {product}")
            else:
                print("       ( no products )")
    return warehouses
# DELETE FUNCTIONS
# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
def delete_supplier():
    while True:
        try:
            suppliers = show_suppliers()
            if suppliers is None: 
                break
            selected_supplier_id=int(input("Enter ID: "))
            data_dict = {"supplier_id": selected_supplier_id}
            selected_supplier = lgc.remove_supplier(data_dict)
            if selected_supplier is None: 
                print("No record found with that ID. Try again.")
                continue
            print(
                f"supplier with Id: {selected_supplier['supplier_id']}\n"
                f"       name: {selected_supplier['name']}\n"
                f"       is deleted from database")
            break
        except Exception as e:
            print(f"Error: {e}")
            continue

def delete_product():
    while True: 
        try: 
            products = show_products()
            if products is None: 
                break
            selected_product_id=int(input("Enter ID: "))
            data_dict = {"product_id": selected_product_id}
            selected_product = lgc.remove_product(data_dict)
            if selected_product is None:
                print("No record found with that ID. Try again.")
                continue
            print(
                f"product with Id: {selected_product['product_id']}\n"
                f"       name: {selected_product['name']}\n"
                f"       is deleted from database")
            break
        except Exception as e:
            print(f"Error: {e}")
            continue

def delete_warehouse():
    while True: 
        try: 
            warehouses = show_warehouses()
            if warehouses is None: 
                break
            selected_warehouse_id=int(input("Enter ID: "))
            data_dict = {"warehouse_id": selected_warehouse_id}
            selected_warehouse = lgc.remove_warehouse(data_dict)
            if selected_warehouse is None:
                print("No record found with that ID. Try again.")
                continue
            print(
                f"warehouse with Id: {selected_warehouse['warehouse_id']}\n"
                f"       name: {selected_warehouse['name']}\n"
                f"       is deleted from database")
            break
        except Exception as e:
            print(f"Error: {e}")
            continue

# EXIT
# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
def exit():
    print("exiting....")
    if db_handler.connection and db_handler.connection.closed == 0:
        db_handler.connection.close()
        print("Closing Connection")
    else:
        print("Connection already closed or not initialized")
    return "EXIT"