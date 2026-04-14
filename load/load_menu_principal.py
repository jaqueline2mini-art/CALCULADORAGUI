from PyQt5 import QtWidgets,uic
from load.load_ventana_calculadora import VentanaCalculadora

class MenuPrincipal(QtWidgets.QMainWindow):
    def __init__(self): 
        super().__init__()
        #indicar la ventana a la que se esta llamando 
        #llamando 
        uic.loadUi("gui/menu_principal.ui",self) 
        #mostrar venta 
        self.showMaximized()
        
        #llamara a la ventana Calculadora
        self.actionCalculadora.triggered.connect(self.ingresarCalculadora)
        self.actionSalir.triggered.connect(self.salir)
    def ingresarCalculadora(self): 
       #crear objeto de la clase ventanaCalculadora
       vc = VentanaCalculadora()
       vc.exec()
    def salir(self):
        self.close()
           
        
        
        