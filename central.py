import conexion as conx
import interfaz as faz 
import psycopg2
from datetime import date
from  menu import Ui_menu
from PyQt6.QtWidgets import  QTableWidget, QTableWidgetItem
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 
import asyncpg
from functools import partial
from typing import List
from conexion import get_cursor


import conexion as conx
import asyncpg
from typing import List
from functools import partial

class principal():
    dia = ''
    
    def __init__(self):
        self.objeto = self

# ===== ELIMINA TODO EL CÓDIGO DUPLICADO Y USA SOLO ESTO: =====

dias_semana = ['lunes', 'martes', 'miercoles', 'jueves', 'viernes', 'sabado']

# Función para ejecutar consultas (versión sincrónica con psycopg2)
def run_query(query: str, params=None):
    cursor = conx.get_cursor()
    if cursor:
        try:
            cursor.execute(query, params or ())
            if query.strip().upper().startswith('SELECT'):
                result = cursor.fetchall()
                return result
            else:
                return True
        except Exception as e:
            print(f"Error en consulta: {e}")
            return False
        finally:
            cursor.close()
    return None

# Devuelve el primer día disponible de la semana
def primer_dia_disponible(valor):
    for dia in dias_semana:
        query = f"SELECT {dia} FROM public.semanas WHERE contador = (SELECT MAX(contador) FROM public.semanas)"
        resultado = run_query(query)
        if resultado and resultado[0][0] is None:
            update = f"UPDATE public.semanas SET {dia} = %s WHERE contador = (SELECT MAX(contador) FROM public.semanas)"
            run_query(update, (int(valor),))
            return dia
    return "semana completa"

def newadd(domingo, fecha):
    contador_result = run_query('SELECT COUNT(*) + 1 FROM public.semanas')
    if contador_result:
        contador = contador_result[0][0]
        return run_query(
            'INSERT INTO public.semanas(fecha, domingo, contador) VALUES (%s, %s, %s)',
            (fecha, domingo, contador)
        )
    return False

def verificar():
    query = """
        SELECT CASE
                 WHEN (domingo IS NULL OR lunes IS NULL OR martes IS NULL OR miercoles IS NULL OR jueves IS NULL
                       OR viernes IS NULL OR sabado IS NULL)
                 THEN TRUE ELSE FALSE END
        FROM public.semanas
        WHERE contador = (SELECT MAX(contador) FROM public.semanas)
    """
    resultado = run_query(query)
    return resultado[0][0] if resultado else False

def agregar(valor):
    return primer_dia_disponible(valor)

def tablasactuales():
    query = """
        SELECT fecha, domingo, lunes, martes, miercoles, jueves, viernes, sabado
        FROM public.semanas ORDER BY fecha ASC
    """
    return run_query(query) or []

def tablasvistas():
    return run_query("SELECT * FROM PUBLIC.vista_junta") or []

def eliminarultimo(dia):
    query = f"""
        UPDATE public.semanas SET {dia} = NULL
        WHERE contador = (SELECT MAX(contador) FROM public.semanas)
    """
    return run_query(query)

def tablascuentas():
    query = """
        SELECT * FROM public.cuentas
        ORDER BY triciclo_total ASC, inversores_total ASC
    """
    return run_query(query) or []

def restar(resto):
    return run_query("UPDATE public.cuentas SET triciclo_total = triciclo_total - %s", (int(resto),))

def recuperar():
    resultado = run_query("SELECT inversores_total FROM public.cuentas")
    return resultado[0][0] if resultado else 0

# ===== ASIGNAR LAS FUNCIONES A LA CLASE PRINCIPAL =====
principal.newadd = staticmethod(newadd)
principal.verificar = staticmethod(verificar)
principal.agregar = staticmethod(agregar)
principal.tablasactuales = staticmethod(tablasactuales)
principal.tablasvistas = staticmethod(tablasvistas)
principal.eliminarultimo = staticmethod(eliminarultimo)
principal.tablascuentas = staticmethod(tablascuentas)
principal.restar = staticmethod(restar)
principal.recuperar = staticmethod(recuperar)