import os
import shutil

# Carpeta a organizar
ruta = input("Introduce la ruta de la carpeta: ")

# Tipos de archivos
tipos = {
    "Imagenes": [".jpg", ".jpeg", ".png", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".avi", ".mov"]
}

for archivo in os.listdir(ruta):
    ruta_completa = os.path.join(ruta, archivo)
    
    if os.path.isfile(ruta_completa):
        extension = os.path.splitext(archivo)[1].lower()
        
        for carpeta, extensiones in tipos.items():
            if extension in extensiones:
                carpeta_destino = os.path.join(ruta, carpeta)
                
                if not os.path.exists(carpeta_destino):
                    os.makedirs(carpeta_destino)
                
                shutil.move(ruta_completa, os.path.join(carpeta_destino, archivo))
                print(f"Movido: {archivo} -> {carpeta}")
