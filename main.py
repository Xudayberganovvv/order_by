from db import db_connect

conn = db_connect()
cur = conn.cursor()
conn. autocommit = True

# cur.execute(
#     "CREATE DATABASE Market"
# )
# print("create database")

# cur.execute(
#     """                       
#     CREATE TABLE PRADUCT(
#     id SERIAL PRIMARY KEY,
#     name VARCHAR(100)
#     )   
     
#      """
# )
# print("praduct yaratildi")



cur.execute(
    "INSERT INTO products(p_name,p_price) VALUES ('Fanta', 15000,('Cola',15000),('Fuse tea',14000)"
)

print("qoshildi")