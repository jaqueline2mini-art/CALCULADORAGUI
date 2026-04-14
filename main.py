from PyQt5 import QtWidgets
# para poder cargar la interfaz se puede crear
import sys

from load.load_menu_principal import MenuPrincipal


def main():
    app = QtWidgets.QApplication(sys.argv)
    ventana = MenuPrincipal() #llamar a la ventana menu principal
    sys.exit(app.exec_())
    
if __name__ == "__main__":
    main()
    
    