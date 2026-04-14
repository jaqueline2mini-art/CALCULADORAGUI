from PyQt5 import QtWidgets,uic
from clases.calculadora import Calculadora

class VentanaCalculadora(QtWidgets.QDialog):
    def __init__(self): 
        super().__init__()
        #indicar la ventana a la que se esta llamando 
        #llamando 
        uic.loadUi("gui/ventana_calculadora.ui",self) 
        #mostrar venta 
        self.show()
        #cuando se de click en el boton 
        #llamara al metodo botonSumarClick
        
        self.boton_sumar.clicked.connect(self.botonSumarClick)
        
    def botonSumarClick(self): 
        #Extraer los valores de las cajas de texto
        #y pasarlos a las propiedades 
        #num1 y num2
        num1 = int(self.edit_numero1.text())
        num2 = int(self.edit_numero2.text())
        #crear objeto de la clase Calculadrora y pasarle los valores como parametro 
        cal= Calculadora(num1, num2)
        #llamar al metodo para sumar
        cal.calcularSuma()
        #mostrar el resultado en la etiqueta
        #de la interfaz
        self.label_resultado.setText(str(cal.resultado))
        
        
        