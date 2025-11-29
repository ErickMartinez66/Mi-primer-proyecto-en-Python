import  psycopg2
import login 

from datetime import date

conexion = psycopg2.connect(
    host="localhost",        # Dirección del servidor PostgreSQL
    port="5432",             # Puerto de PostgreSQL (por defecto es 5432)
    database="Triciclonuevo",    # Nombre de tu base de datos
    user="postgres",       # Usuario de PostgreSQL
    password="Blanca23*"   # Contraseña del usuario
)
conexion.autocommit = True
def get_cursor():

    return  conexion.cursor()






