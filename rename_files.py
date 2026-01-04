# Script para renombrar archivos de musica

# Librerias
from pathlib import Path

# Funcion para crear el nuevo nombre
def change_name(file_name, suffix):
    file_name = file_name.removesuffix(suffix) # eliminar el sufijo
    new_name = ""

    for char in file_name:
        if (not char.isalpha() and not char.isdigit() and not char.isspace()):
            continue
        if (char.isupper()): char = char.lower()
        if (char.isspace()): char = "_"

        new_name += char

    return new_name

# Entrada de usuario
ruta_str = input("Ingresa la ruta de la carpeta con los archivos: ")

ruta = Path(ruta_str)

for file in ruta.iterdir():
    new_name = change_name(file.name, file.suffix)
    new_path = file.with_name(new_name + file.suffix)
    file.rename(new_path)
