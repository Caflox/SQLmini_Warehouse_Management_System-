# ||||||||||||||||||||||||||||||||||||||||||||||
#                      HANDLER
# ||||||||||||||||||||||||||||||||||||||||||||||
import psycopg2
import psycopg2.extras
from psycopg2 import sql
import src.config.cfg as cfg


class DatabaseHandler: 
    def __init__(self, conn_info):
        self.host = conn_info["HOST"]
        self.database = conn_info["DATABASE"]
        self.user = conn_info["USER"]
        self.password = conn_info["PASSWORD"]
        self.connection = None 
        print("DatabaseHandler Initialized")
# CONNECTION
# |||||||||||||||||||||||||||||||||||||||||||||
    def connect(self):
        self.connection = psycopg2.connect(
            host = self.host,
            database = self.database,
            user = self.user,
            password = self.password
        )
        with self.connection:
            with self.connection.cursor(cursor_factory=psycopg2.extras.DictCursor) as cur:
                # ----CREATE TABLE IF NOT EXISTS----
                cfg.create_supplier_table(cur)
                cfg.create_product_table(cur)
                cfg.create_warehouse_table(cur)
                cfg.create_product_warehouse_table(cur)
# INSERT DATAS
# |||||||||||||||||||||||||||||||||||||||||||||       
    def insert_data(self, table, data_dict):
        if self.connection is None or self.connection.closed !=0:
            self.connect()

        inserted_data = None

        try:
            with self.connection:
                with self.connection.cursor(cursor_factory=psycopg2.extras.DictCursor) as cur:
                    if table == 'product_warehouse':
                        # --- Control capacity of warehouse ---
                        verify_query=sql.SQL(
                            """
                            SELECT capacity
                            FROM warehouse
                            WHERE warehouse_id = {}
                            """
                        ).format(sql.Literal(data_dict['warehouse_id']))
                        cur.execute(verify_query)
                        capacity=cur.fetchone()[0]

                        count_query=sql.SQL(
                            """
                            SELECT COUNT(*) 
                            FROM product_warehouse
                            WHERE warehouse_id = {}
                            """
                        ).format(sql.Literal(data_dict['warehouse_id']))
                        cur.execute(count_query)
                        product_count = cur.fetchone()[0]

                        # --- Duplicate control ---
                        duplicate_check = sql.SQL(
                            """
                            SELECT 1 
                            FROM product_warehouse 
                            WHERE product_id = {} AND warehouse_id = {}
                            """
                        ).format(
                        sql.Literal(data_dict['product_id']),
                        sql.Literal(data_dict['warehouse_id'])
                        )
                        
                        cur.execute(duplicate_check)
                        if cur.fetchone():
                            print("Product already exists in this warehouse.")
                            return None
                        
                        # --- Capacity limit ---
                        if product_count >= capacity:
                            print("Warehouse is full, cannot added this product")
                            return None
                        
                    # ---   INSERT    ---
                    insert_query = sql.SQL(
                        """
                        INSERT INTO {} ({})
                        VALUES ({})
                        RETURNING *;
                        """
                    ).format(
                    sql.Identifier(table),
                    sql.SQL(', ').join(map(sql.Identifier, data_dict.keys())),
                    sql.SQL(', ').join(map(sql.Literal, data_dict.values()))
                    )
                    cur.execute(insert_query)
                    inserted_data=cur.fetchone()      

        except Exception as e: 
            print(f"Error: {e}")
            self.connection.rollback()

        return inserted_data
    
 # GET DATAS
# ||||||||||||||||||||||||||||||||||||||||||||| 
    def get_data(self, table):
        if self.connection is None or self.connection.closed != 0: 
            self.connect()
        get_datas=None
        try:
            with self.connection:
                with self.connection.cursor(cursor_factory=psycopg2.extras.DictCursor) as cur:
                    if table == "warehouse":
                        show_query = sql.SQL(
                            """
                            SELECT warehouse.warehouse_id, warehouse.name, warehouse.capacity,
                            COALESCE(STRING_AGG(product.name, ', '), '') AS products
                            FROM warehouse
                            LEFT JOIN product_warehouse 
                            ON warehouse.warehouse_id = product_warehouse.warehouse_id
                            LEFT JOIN product 
                            ON product.product_id = product_warehouse.product_id
                            GROUP BY warehouse.warehouse_id, warehouse.name, warehouse.capacity
                            ORDER BY warehouse.name;
                            """
                        )
                        cur.execute(show_query)
                        get_datas=cur.fetchall()
                    else:
                        show_query=sql.SQL(
                            """
                            SELECT * 
                            FROM {}
                            """
                        ).format(
                            sql.Identifier(table)
                        )
                        cur.execute(show_query)
                        get_datas = cur.fetchall()
        except Exception as e: 
            print(f"Error as {e}")
            self.connection.rollback()
        return get_datas
# REMOVE DATAS
# |||||||||||||||||||||||||||||||||||||||||||||
    def remove_data(self, table, data_dict):
        if self.connection is None or self.connection.closed !=0: 
            self.connect()
        removed_datas = None
        try:
            with self.connection:
                with self.connection.cursor(cursor_factory=psycopg2.extras.DictCursor) as cur:
                    remove_query = sql.SQL(
                    """
                    DELETE FROM {}
                    WHERE {} = {}
                    RETURNING *;
                    """).format(
                        sql.Identifier(table),
                        sql.Identifier(list(data_dict.keys())[0]),
                        sql.Literal(list(data_dict.values())[0])
                    )
                    cur.execute(remove_query)
                    removed_datas=cur.fetchone()
        except Exception as e:
            print(f"Error is : {e}")
            self.connection.rollback()
        return removed_datas

