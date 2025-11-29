import os
import sys
from PyQt6.uic import compileUi

def convert_ui_to_py(ui_file, py_file):
    with open(ui_file, "r") as ui, open(py_file, "w") as py:
        compileUi(ui, py)
    print(f"Archivo '{ui_file}' convertido a '{py_file}'.")

if __name__ == "__main__":
    # Cambia estos nombres de archivo según tus necesidades
    ui_file = "menu.ui"  # Archivo .ui de entrada
    py_file = "menu.py"  # Archivo .py de salida

    if os.path.exists(ui_file):
        convert_ui_to_py(ui_file, py_file)
    else:
        print(f"No se encontró el archivo '{ui_file}'. Asegúrate de que esté en el mismo directorio.")

   
