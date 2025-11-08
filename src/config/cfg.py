# ||||||||||||||||||||||||||||||||||||||||||||||
#                CONFIG DATA 
# ||||||||||||||||||||||||||||||||||||||||||||||
# IMPORTS
import os 


# LIST OF TABLES 
SUPPLIER_TABLE = os.getenv("SUPPLIER_TABLE", "supplier")
PRODUCT_TABLE = os.getenv("PRODUCT_TABLE", "product")
WAREHOUSE_TABLE = os.getenv("WAREHOUSE_TABLE", "warehouse")
PRODUCT_WAREHOUSE = os.getenv("PRODUCT_WAREHOUSE_TABLE", "product_warehouse")

# CREATE TABLE 
            # SUPPLIER
def create_supplier_table(cur):
    create_supplier_table_query ="""
        CREATE TABLE IF NOT EXISTS supplier ( 
            supplier_id  SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            country VARCHAR(100)
        );
        """
    cur.execute(create_supplier_table_query)

            # PRODUCT
def create_product_table(cur):
    create_product_table_query="""
    CREATE TABLE IF NOT EXISTS product (
        product_id SERIAL PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        category VARCHAR(100) NOT NULL,
        unit_price INT NOT NULL,
        supplier_id INT REFERENCES supplier(supplier_id) ON DELETE CASCADE 
    );
    """
    cur.execute(create_product_table_query)

            # WAREHOUSE
def create_warehouse_table(cur):
    create_warehouse_table_query="""
    CREATE TABLE IF NOT EXISTS warehouse (
        warehouse_id SERIAL PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        capacity INT NOT NULL 
    );
    """
    cur.execute(create_warehouse_table_query)

            # PRODUCT_WAREHOUSE
def create_product_warehouse_table(cur):
    create_product_warehouse_table_query="""
    CREATE TABLE IF NOT EXISTS product_warehouse(
        unique_id SERIAL PRIMARY KEY,
        product_id INT REFERENCES product(product_id) ON DELETE CASCADE,
        warehouse_id INT REFERENCES warehouse(warehouse_id) ON DELETE CASCADE,
        UNIQUE (product_id, warehouse_id)
    );
    """
    cur.execute(create_product_warehouse_table_query)

      
    
