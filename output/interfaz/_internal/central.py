import conexion as conx
import interfaz as faz 
import psycopg2
from datetime import date
from  menu import Ui_menu
from PyQt6.QtWidgets import  QTableWidget, QTableWidgetItem
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 
import pandas as pd

class principal():
 dia =''
 def __init__(self):
    
    self.objeto= self
    
    
    
 def newadd(domingo,fecha):
        
        cursor=conx.get_cursor()
        consultacontador='SELECT COUNT(*)+1 FROM public.semanas'
        cursor.execute(consultacontador)
        contador=cursor.fetchone()[0]
        
        consultainsertar ="insert into public.semanas(fecha,domingo,contador)VALUES(%s,%s,%s)"
        print(domingo)
        cursor.execute(consultainsertar,(fecha,domingo,contador))
        print(' se ejecuto esta parte ')
    
 def verificar():
    cursor=conx.get_cursor()
        
    
    consulta ="""SELECT 
                      CASE 
                            WHEN (domingo IS NULL OR lunes IS NULL OR martes IS NULL OR miercoles IS NULL OR jueves is NULL or viernes IS NULL OR sabado IS NULL) THEN TRUE 
                            ELSE FALSE 
                      END AS resultado
                  FROM PUBLIC.semanas
                  WHERE contador = (SELECT MAX(contador) FROM  public.semanas);"""   
    cursor.execute(consulta)
    
    return cursor.fetchone()[0]
       
 
 def agregar(valor):
            cursor=conx.get_cursor()
            dia='domingo '
            
            
            consultainsertar = "SELECT lunes FROM public.semanas WHERE contador =(SELECT MAX(contador) from public.semanas);"
           # print(cursor.fetchone()[0])
            cursor.execute(consultainsertar)
            
            if cursor.fetchone()[0] is None:
                consultactua="UPDATE public.semanas set lunes =%s WHERE contador= (SELECT MAX(contador) FROM  public.semanas);" 
                valor
                cursor.execute(consultactua,(int(valor),) ) 
                dia='lunes '
                
                
                
            else:
             
             consultainsertar = "SELECT martes FROM public.semanas WHERE contador =(SELECT MAX(contador) from public.semanas);"
             cursor.execute(consultainsertar)
             if cursor.fetchone()[0] is None:
                       consultactua="UPDATE public.semanas set martes =%s WHERE contador= (SELECT MAX(contador) FROM  public.semanas);" 
                       valor
                       cursor.execute(consultactua,(int(valor),))
                       dia='martes '
                       
                       
                       #la coma luego de el parametro al usar int() indica q es una tupla de un solo valor poque podrian ser varios   
             else:
                  
              consultainsertar = "SELECT miercoles FROM public.semanas WHERE contador =(SELECT MAX(contador) from public.semanas);"
              cursor.execute(consultainsertar)
              if cursor.fetchone()[0] is None:
                       consultactua="UPDATE public.semanas set miercoles =%s WHERE contador= (SELECT MAX(contador) FROM  public.semanas);" 
                       valor
                       cursor.execute(consultactua,(int(valor),)) 
                       dia='miercoles '
                       
                       
              else:
               consultainsertar = "SELECT jueves FROM public.semanas WHERE contador =(SELECT MAX(contador) from public.semanas);"
               cursor.execute(consultainsertar)
               if cursor.fetchone()[0] is None:
                       consultactua="UPDATE public.semanas set jueves =%s WHERE contador= (SELECT MAX(contador) FROM  public.semanas);" 
                       valor
                       cursor.execute(consultactua,(int(valor),)) 
                       dia='jueves '
                       
                       
                        
               else:
                consultainsertar = "SELECT viernes FROM public.semanas WHERE contador =(SELECT MAX(contador) from public.semanas);"
                cursor.execute(consultainsertar)
                if cursor.fetchone()[0] is None:
                       consultactua="UPDATE public.semanas set viernes =%s WHERE contador= (SELECT MAX(contador) FROM  public.semanas);" 
                       valor
                       cursor.execute(consultactua,(int(valor),)) 
                       dia='viernes '
                       
                       
                        
                else:
                     consultainsertar = "SELECT sabado FROM public.semanas WHERE contador =(SELECT MAX(contador) from public.semanas);"
                     cursor.execute(consultainsertar)
                     if cursor.fetchone()[0] is None:
                       consultactua="UPDATE public.semanas set sabado =%s WHERE contador= (SELECT MAX(contador) FROM  public.semanas);" 
                       valor
                       cursor.execute(consultactua,(int(valor),))  
                       dia='sabado '
                       
            return dia 
                
 def tablasactuales():
     cursor=conx.get_cursor()
    
     
     cursor.execute("SELECT fecha,domingo,lunes,martes,miercoles,jueves,viernes,sabado FROM public.semanas ORDER BY fecha ASC ")
     rows = cursor.fetchall()
     cursor.close()
     return rows  # Cerramos el cursor tras ejecutar la consulta
 
 def grafico ():
     query = "SELECT * FROM public.vista_total"
     df = pd.read_sql(query, conx.conexion)

# Seleccionar la columna que represente el crecimiento
     col_x = df.columns[0]  # Primera columna como eje X (por ejemplo, semanas)
     col_y = df.columns[1]  # Columna que representa el crecimiento (por ejemplo, acumulación)

# Crear el gráfico de barras con Seaborn
     plt.figure(figsize=(8, 6))
     sns.lineplot(x=col_x, y=col_y, data=df)

# Configuración del gráfico
     
     plt.ylabel("Crecimiento")
     plt.title("Gráfico de Crecimiento")
     plt.grid(True)

# Mostrar gráfico
     plt.show()

# Cerrar conexión

        

# Consulta SQL

# Consulta SQL



     
 def tablasvistas():
     cursor=conx.get_cursor()
    
     
     cursor.execute("SELECT * FROM PUBLIC.vista_junta")
     rows = cursor.fetchall()
     cursor.close()
     return rows  
  
 def eliminarultimo (dia):
     
     cursor=conx.get_cursor()
     
     consulta=f"""
                UPDATE public.semanas
                SET {dia} = NULL
                WHERE contador = (
                SELECT MAX(contador)
                FROM public.semanas
                );"""
     
     cursor.execute(consulta,(dia,)) 
     
 def tablascuentas():
     cursor=conx.get_cursor()
    
     
     cursor.execute("""SELECT * FROM public.cuentas 
                    ORDER BY triciclo_total ASC, inversores_total ASC """)
     rows = cursor.fetchall()
     cursor.close()
     return rows          
 
 def restar(resto):
     cursor=conx.get_cursor()
     consulta="update public.cuentas set triciclo_total = triciclo_total-%s"
     resto
     cursor.execute(consulta,(int(resto),))                
      
 def recuperar():
     cursor=conx.get_cursor() 
     cursor.execute("select inversores_total from public.cuentas")              
     total=cursor.fetchone()[0]
     return total
     


 