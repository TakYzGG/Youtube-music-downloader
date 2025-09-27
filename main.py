# -- Descargar musica en MP3 desde youtube

# -- Librerias --
import os
from sys import platform
from yt_dlp import YoutubeDL

# -- Crear config --
def create_config():
    with open(".config", "w") as file:
        file.write("mp3,192,Descargas") # formato, kbps, carpeta

# -- Cargar config --
def load_config():
    with open(".config", "r") as file:
        config = file.read()
    formato, kbps, carpeta = config.split(",")
    config = {'format': 'bestaudio/best', 'extractaudio': True, 'audioformat': 'mp3', 'outtmpl': f'{carpeta}/%(title)s.%(ext)s', 'postprocessors': [{'key': 'FFmpegExtractAudio', 'preferredcodec': formato, 'preferredquality': kbps}]}
    return config, carpeta

# -- Guardar config --
def save_config(config, carpeta):
    formato = config['postprocessors'][0]['preferredcodec']
    kbps = config['postprocessors'][0]['preferredquality']
    with open(".config", "w") as file:
        file.write(f"{formato},{kbps},{carpeta}")

# -- Limpiar pantalla --
def clean_screen():
    if platform.startswith("linux"):
        os.system("clear")
    elif platform.startswith("win"):
        os.system("cls")

# -- Descargar audio --
def download_sound(config):
    # Descargar el audio
    try:
        with YoutubeDL(config) as ydl:
            ydl.download([url])
        print("Descarga exitosa")
        input("Continuar")
    except:
        print("Error al descargar")
        input("Continuar")

# -- Opciones --
def audio_settings():
    global carpeta # Usar la variable global de la carpeta
    while True:
        clean_screen()
        print("-- Configuracion --")
        print("[1] Calidad (kbps)")
        print("[2] Formato")
        print("[3] Carpeta de descargas")
        print("[*] Salir")
        opt = int(input(">>> "))

        if opt == 1:
            clean_screen()
            print("-- Calidad del audio --")
            print("[1] 64 kbps")
            print("[2] 128 kbps")
            print("[3] 192 kbps")
            print("[4] 256 kbps")
            print("[5] 320 kbps")
            print("[*] Salir")
            print(f"Actual: {config['postprocessors'][0]['preferredquality']} kbps")
            opt = int(input(">>> "))
            if opt == 1: config['postprocessors'][0]['preferredquality'] = "64"
            elif opt == 2: config['postprocessors'][0]['preferredquality'] = "128"
            elif opt == 3: config['postprocessors'][0]['preferredquality'] = "192"
            elif opt == 4: config['postprocessors'][0]['preferredquality'] = "256"
            elif opt == 5: config['postprocessors'][0]['preferredquality'] = "320"
            else: continue

        elif opt == 2:
            clean_screen()
            print("-- Formato del audio --")
            print("[1] Flac")
            print("[2] Mp3")
            print("[3] Opus")
            print("[*] Salir")
            print(f"Actual: {config['postprocessors'][0]['preferredcodec']}")
            opt = int(input(">>> "))
            if opt == 1: config['postprocessors'][0]['preferredcodec'] = "flac"
            elif opt == 2: config['postprocessors'][0]['preferredcodec'] = "mp3"
            elif opt == 3: config['postprocessors'][0]['preferredcodec'] = "opus"
            else: continue

        elif opt == 3:
            clean_screen()
            print("-- Carpeta de descargas --")
            print("[1] Cambiar carpeta")
            print("[*] Salir")
            print(f"Actual: {carpeta}")
            opt = int(input(">>> "))
            if opt == 1: 
                carpeta = input("Carpeta nueva: ")
                config['outtmpl'] = f"{carpeta}/%(title)s.%(ext)s"
            else: continue

        else: break

# -- Config inicial --
# Crear la configuracion si no existe
if not (os.path.exists(".config")):
    create_config()

# Cargar la configuracion
config, carpeta = load_config()

# Crear la carpeta donde se va a descargar la musica si no existe
if not (os.path.exists(carpeta)):
    os.mkdir(carpeta)

# -- Menu --
while True:
    clean_screen()
    print("-- Youtube Music Downloader --")
    print("[1] Descargar audio")
    print("[2] Configuracion")
    print("[*] Salir")
    opt = int(input(">>> "))

    if opt == 1:
        clean_screen()
        url = input("Url del video/playlist: ")
        download_sound(config)

    elif opt == 2:
        audio_settings()
        save_config(config, carpeta)

    else: break
