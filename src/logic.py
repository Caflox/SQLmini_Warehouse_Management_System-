# ||||||||||||||||||||||||||||||||||||||||||||||
#                  LOGIC
# ||||||||||||||||||||||||||||||||||||||||||||||
from src.handler import DatabaseHandler
import src.config.cfg as cfg 
import src.config.connection as conn
db_handler = DatabaseHandler(conn.conn_info)

class Logic_system:
    def __init__(self):
        print("Logic Initialized")
# ADD_PROMPT's 
# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
    def add_supplier(self, data_dict):
        supplier = db_handler.insert_data(cfg.SUPPLIER_TABLE,data_dict)
        return supplier 
    
    def add_product(self, data_dict):
        product = db_handler.insert_data(cfg.PRODUCT_TABLE, data_dict)
        return product
    
    def add_warehouse(sefl, data_dict):
        warehouse =db_handler.insert_data(cfg.WAREHOUSE_TABLE, data_dict)
        return warehouse
    
    def add_product_to_warehouse(self, data_dict):
        product_warehouse=db_handler.insert_data(cfg.PRODUCT_WAREHOUSE, data_dict)
        return product_warehouse
    
# SHOW_PROMPT's 
# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
    def show_suppliers(self):
        suppliers = db_handler.get_data(cfg.SUPPLIER_TABLE)
        return suppliers
    
    def show_products(self):
        products = db_handler.get_data(cfg.PRODUCT_TABLE)
        return products
    
    def show_warehouses(self):
        warehouses = db_handler.get_data(cfg.WAREHOUSE_TABLE)
        return warehouses
# REMOVE PROMPT's
# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||  
    def remove_supplier(self, data_dict):
        removed_supplier = db_handler.remove_data(cfg.SUPPLIER_TABLE, data_dict)
        return removed_supplier

    def remove_product(self, data_dict):
        removed_product = db_handler.remove_data(cfg.PRODUCT_TABLE, data_dict)
        return removed_product
    
    def remove_warehouse(self, data_dict):
        removed_warehouse = db_handler.remove_data(cfg.WAREHOUSE_TABLE, data_dict)
        return removed_warehouse