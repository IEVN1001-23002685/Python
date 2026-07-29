import  subprocess as sub
import  pyautogui as auto
from time import sleep

def interpretar (comando):
    comando = comando.lower().split(' ')

    mostrar_video = 'youtube' in comando
    abrir_notas = 'bloc' in comando
    conversacion = 'hola' in comando

    if mostrar_video:
        abrir_youtube()
    elif abrir_notas:
        abrir_blocNotas()
    elif conversacion:
        comenzar_conversacion()
    else:
        print("No entendi")

def abrir_youtube ():
    print("Abriendo YouTube")
    sub.call('start chrome.exe https://www.youtube.com', shell=True)
    sleep(5)
    auto.press("Tab")
    auto.press("Tab")
    auto.press("Tab")
    auto.press("Tab")
    cancion_nombre = "Safaera"
    auto.write(cancion_nombre)
    auto.press("Enter")

def abrir_blocNotas ():
    print("Abriendo Bloc de notas")
    sub.call('start notepad.exe', shell=True)
    sleep(1)
    texto = "Escribe lo que quieras"
    auto.write(texto)

def comenzar_conversacion ():
    texto = "Hola, como estas?"
    auto.write(texto)
    sleep(15)
    respuesta = "Me alegro que tengas un gran dia!"
    auto.write(respuesta)

print("Escribe una orden")
coamdo_usuario = input("Ordene ")
interpretar(coamdo_usuario)