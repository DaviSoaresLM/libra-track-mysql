# Conexão com database
import mysql.connector

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="davi",
        password="8898",
        database="libratack"
    )
