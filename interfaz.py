

import sys


from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication,  QMainWindow, QMessageBox,QDialog,QHeaderView,QCalendarWidget,QLineEdit,QFrame,QTableWidgetItem,QHBoxLayout
from login import Ui_Dialog 
from  menu import Ui_menu
import central as cen



class MenuWindow(QDialog):
  
    def __init__(self):
        self.dia="" 
        
        super().__init__()
        
        self.ui = Ui_menu()  # Instancia la clase de la interfaz
        self.ui.setupUi(self)
        self.ui.stackedWidget.addWidget(self.ui.page_1)
        self.ui.stackedWidget.addWidget(self.ui.page_2)
        self.ui.stackedWidget.addWidget(self.ui.page_3)
        self.ui.stackedWidget.addWidget(self.ui.page_4)
        self.ui.calendario.selectionChanged.connect(self.fecha)
        self.ui.seleccionl.setVisible(False)
        self.ui.elisi.setVisible(False)
        self.ui.yoasi.setVisible(False)
        self.ui.botoneliminarultimo.setVisible(False)
        
        self.ui.stackedWidget.setCurrentIndex(1)
        
        header = self.ui.Tsemana.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        #header2 = self.ui.Tdissemana.horizontalHeader()
       #
       # header2.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        
        #esto es para eliminar los desplazamientos de el texxt edit 
       
        self.ui.labelcalendario.setVisible(False)
        self.verdia()
        self.ui.menuagregar.clicked.connect(self.show_page1)
       # self.ui.botongrafico.clicked.connect(self.show_page2)
        self.ui.botonganancia.clicked.connect(self.show_page4)
        self.ui.botonactual.clicked.connect(self.show_page3)
        self.ui.botoninsertar.clicked.connect(self.valor)
        self.ui.botoninsertar.clicked.connect(self.verdia)
        self.ui.botonactual.clicked.connect(self.creartablasA)
        self.ui.botonactual.clicked.connect(self.crearvista )
        self.ui.botoneliminarultimo.clicked.connect(self.ultima )
        self.ui.botongrafico.clicked.connect(self.graficos )
        self.ui.botonganancia.clicked.connect(self.creartcuentas )
        self.ui.botonganancia.clicked.connect(self.liquidez )
        self.ui.botonresto.clicked.connect(self.diferencia )
        #self.ui.Grande.clicked.connect(self.make_responsive)
        
      
   
    def show_page1(self):
        # Cambiar a la segunda página
              
              self.ui.stackedWidget.setCurrentIndex(0)   
    
        # Cambiar a la segunda página
                          
    def show_page3(self):
        # Cambiar a la segunda página
              self.ui.stackedWidget.setCurrentIndex(2)
    def show_page4(self):
        # Cambiar a la segunda página
              self.ui.stackedWidget.setCurrentIndex(3)   
    
    def valor(self):
     
     if self.ui.calendario.isVisible():    
       if(self.ui.textagregar.toPlainText()=="" ):
           self.ui.seleccionl.setVisible(True)
       else:
            self.ui.seleccionl.setVisible(False)
            self.ui.textagregar.setFocus()
            print(f'eso {self.ui.textagregar.toPlainText().strip()}')
            domingo = int(self.ui.textagregar.toPlainText())
            cen.principal.newadd(domingo,fecha1)
            print(type(domingo))
            QMessageBox.information(self, "Agregado", "Agregado con exito")
            self.ui.textagregar.setText("")
            
     elif (self.ui.textagregar.toPlainText()=="" ):
           self.ui.botoneliminarultimo.setVisible(False)
           self.ui.seleccionl.setVisible(True)
           
     else: 
        self.ui.seleccionl.setVisible(False)
        newvalor=self.ui.textagregar.toPlainText()
        self.dia=cen.principal.agregar(newvalor)
        self.ui.seleccionl.setVisible(False)
        self.ui.botoneliminarultimo.setVisible(True) 
        self.ui.textagregar.setText("")
            
    def fecha(self):
        global fecha1 
        fecha1 = self.ui.calendario.selectedDate().toString("yyyy-MM-dd")
        print(fecha1)
        return fecha1
    
    def verdia(self):
        
        if cen.principal.verificar():
             self.ui.calendario.setVisible(False)
             self.ui.labelcalendario.setVisible(True)
        else:
          self.ui.calendario.setVisible(True)
          self.ui.labelcalendario.setVisible(False)
          
    def creartablasA (self ):
        rows=cen.principal.tablasactuales()     
        self.ui.Tsemana.setRowCount(len(rows))
        # Establecemos el número de columnas basándonos en la cantidad de campos en la consulta
        self.ui.Tsemana.setColumnCount(len(rows[0]))

        # Iteramos sobre cada fila obtenida de la base de datos
        for i, row in enumerate(rows):
            # Iteramos sobre cada columna de la fila
            for j, value in enumerate(row):
                # Asignamos cada valor a una celda del `QTableWidget`
                self.ui.Tsemana.setItem(i, j, QTableWidgetItem(str(value)))   
                
    def crearvista (self ):
        rows=cen.principal.tablasvistas()     
        self.ui.Tvistasjuntas.setRowCount(len(rows))
        # Establecemos el número de columnas basándonos en la cantidad de campos en la consulta
        self.ui.Tvistasjuntas.setColumnCount(len(rows[0]))

        # Iteramos sobre cada fila obtenida de la base de datos
        for i, row in enumerate(rows):
            # Iteramos sobre cada columna de la fila
            for j, value in enumerate(row):
                # Asignamos cada valor a una celda del `QTableWidget`
                self.ui.Tvistasjuntas.setItem(i, j, QTableWidgetItem(str(value)))
   
    def ultima (self):
        cen.principal.eliminarultimo(self.dia)  
        QMessageBox.information(self, "Eliminacíon", "Eliminado con exito")
    
    def graficos(arg1,arg2):
        cen.principal.grafico()     
    
    def creartcuentas (self ):
        rows=cen.principal.tablascuentas()     
        self.ui.tablacuentas.setRowCount(len(rows))
        # Establecemos el número de columnas basándonos en la cantidad de campos en la consulta
        self.ui.tablacuentas.setColumnCount(len(rows[0]))

        # Iteramos sobre cada fila obtenida de la base de datos
        for i, row in enumerate(rows):
            # Iteramos sobre cada columna de la fila
            for j, value in enumerate(row):
               
                self.ui.tablacuentas.setItem(i, j, QTableWidgetItem(str(value)))         
            
    def diferencia(self):
        resto= self.ui.textrestar.toPlainText() 
        cen.principal.restar(resto)    
        self.ui.textrestar.setText("")    
        self.creartcuentas()

    def liquidez(self):
        if cen.principal.recuperar()>= 650000:
           self.ui.elino.setVisible(False)
           self.ui.elisi.setVisible(True)
        
        if cen.principal.recuperar()>= 480000:
           self.ui.yoano.setVisible(False)
           self.ui.yoasi.setVisible(True)
        
        
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PyQt6.QtCore import Qt
from interfaz import Ui_Dialog  # Asegúrate de importar correctamente tu archivo .py generado por PyQt6

class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()  # Instancia la clase de la interfaz
        self.ui.setupUi(self)  # Configura la interfaz en esta ventana
        
      
        
        self.ui.botoninicio.clicked.connect(self.logearse)

        self.ui.usuariofila.installEventFilter(self)
        self.ui.password.installEventFilter(self)

    def eventFilter(self, obj, event):
        if event.type() == event.Type.KeyPress and event.key() == Qt.Key.Key_Return:
            if obj == self.ui.usuariofila:
                self.ui.password.setFocus()
                return True  # Indica que el evento fue manejado
            elif obj == self.ui.password:
                self.logearse()
                return True  # Indica que el evento fue manejado
        return super().eventFilter(obj, event)  # Procesar el evento de teclas normales para password

    def logearse(self):
        # Imprimir usuario y contraseña en la consola
        print(f'Usuario: {self.ui.usuariofila.text()}   Contraseña: {self.ui.password.text()}')
        
        if self.ui.usuariofila.text() == 'admin' and self.ui.password.text() == '12345':
            QMessageBox.information(self, "Inicio de sesión", "Todo OK")
            self.close()
            self.second_dialog = MenuWindow()
            self.second_dialog.show()
        else:
            QMessageBox.warning(self, "Error", "Usuario o contraseña incorrectos")




if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())
    


