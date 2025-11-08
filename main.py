# ||||||||||||||||||||||||||||||||||||||||||||||
#                      MAIN
# ||||||||||||||||||||||||||||||||||||||||||||||
print()
import src.config.main_functions as f

while True:
    print("===========================")
    print("         WAREHOUSE         ")
    print("                           ")
    print("option menu:               ")
    print("                           ")
    print("     [1]add supplier       ")
    print("     [2]add warehouse      ")
    print("     [3]add product        ")
    print("                           ")
    print("     [4]add product to     ")
    print("        warehouse          ")
    print("                           ")
    print("     [5]show suppliers     ")
    print("     [6]show warehouses    ")
    print("     [7]show products      ")
    print("                           ")
    print("     [8]delete suppliers   ")
    print("     [9]delete warehouses  ")
    print("     [10]delete products   ")
    print("                           ")
    print("     [0]exit               ")
    print("===========================")
    try:
        option = int(input("Enter option: "))
    except Exception as e:
        print(f"Error: {e}")
        continue
    actions = { 
        1:  lambda: f.add_supplier(),
        2:  lambda: f.add_warehouse(),
        3:  lambda: f.add_product(),

        4:  lambda: f.add_product_to_warehouse(),

        5:  lambda: f.show_suppliers(),
        6:  lambda: f.show_warehouses(),
        7:  lambda: f.show_products(),

        8:  lambda: f.delete_supplier(),
        9:  lambda: f.delete_warehouse(),
        10: lambda: f.delete_product(),
    }
    if option == 0:
        f.exit()
        break
    
    action = actions.get(option)
    action() if action else print("out of the range")
    print()

   
