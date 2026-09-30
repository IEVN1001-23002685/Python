import speech_recognition as sr
import subprocess as sub
import pyautogui as auto
import pyttsx3 as voz
import os
from datetime import datetime
from time import sleep
import urllib.parse

def interpretar(comando_de_audio):
    comando_de_audio = comando_de_audio.split(' ')

    mostrar_video = ('YouTube') in comando_de_audio
    mostrar_sito = ('sito') in comando_de_audio
    decir_hora = ('hora') in comando_de_audio
    volumen_arriba = ('sube') in comando_de_audio
    volumen_abajo = ('baja') in comando_de_audio
    mostrar_correo = ('correo') in comando_de_audio
    decir_chiste = ('chiste') in comando_de_audio
    reiniciar_pc = ('reinicia') in comando_de_audio
    limpiar_archivos = ('limpia') in comando_de_audio
    limpiar_papelera = ('papelera') in comando_de_audio
    buscar = ('Busca') in comando_de_audio

    if mostrar_video is True:
        abrir_youtube()
    elif mostrar_sito is True:
        abrir_sito()
    elif decir_hora is True:
        hora()
    elif volumen_arriba is True:
        subirVolumen()
    elif volumen_abajo is True:
        bajarVolumen()
    elif buscar is True:
        busqueda()
    elif mostrar_correo is True:
        abrir_correo()
    elif decir_chiste is True:
        contar_chiste()
    elif reiniciar_pc:
        reiniciar_computadora()
    elif limpiar_archivos:
        limpiar_temporales()
    elif limpiar_papelera:
        vaciar_papelera()


def abrir_youtube():
    nombre = voz.init()
    nombre.setProperty('rate', 150)
    nombre.setProperty('voice', r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_ZIRA_11.0')
    nombre.say('Abriendo YouTube')
    nombre.runAndWait()
    sub.call('start chrome.exe https://www.youtube.com', shell=True)


def abrir_sito():
    usuario = os.environ.get("SITO_USUARIO")
    contrasena = os.environ.get("SITO_PASSWORD")
    if not usuario or not contrasena:
        raise RuntimeError(
            "Faltan las variables de entorno SITO_USUARIO y SITO_PASSWORD"
        )
    nombre = voz.init()
    nombre.setProperty('rate', 150)
    nombre.setProperty('voice', r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-MX_ZIRA_11.0')
    nombre.say('Abriendo SITO')
    sub.call('start chrome.exe https://sito.utleon.edu.mx/', shell=True)
    sleep(20)
    auto.press("Tab")
    auto.write(usuario)
    auto.press("Tab")
    auto.write(contrasena)
    auto.press("Enter")
    nombre.runAndWait()


def hora():
    nombre = voz.init()
    nombre.setProperty('rate', 150)
    nombre.setProperty('voice', r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-MX_ZIRA_11.0')
    ahora = datetime.now()
    hora = ahora.strftime("%H:%M")
    nombre.say("Son las " + hora)
    nombre.runAndWait()


def subirVolumen():
    nombre = voz.init()
    nombre.setProperty('rate', 150)
    nombre.setProperty('voice', r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-MX_ZIRA_11.0')
    nombre.say('Subiendo volumen')
    nombre.runAndWait()
    auto.press("volumeup")


def bajarVolumen():
    nombre = voz.init()
    nombre.setProperty('rate', 150)
    nombre.setProperty('voice', r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-MX_ZIRA_11.0')
    nombre.say('Bajando volumen')
    nombre.runAndWait()
    auto.press("volumedown")


def abrir_correo():
    nombre = voz.init()
    nombre.setProperty('rate', 150)
    nombre.setProperty('voice', r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-MX_ZIRA_11.0')
    nombre.say('Abriendo tu correo')
    sub.call('start chrome.exe https://mail.google.com/mail/u/0/', shell=True)
    sleep(15)
    auto.press("Tab")
    auto.press("Tab")
    auto.press("Tab")
    auto.press("Tab")
    auto.press("Tab")
    auto.press("Tab")
    auto.press("Tab")
    auto.press("Tab")
    auto.press("Tab")
    auto.press("Tab")
    auto.press("Tab")
    auto.press("Tab")
    auto.press("Tab")
    auto.press("Enter")
    nombre.runAndWait()


def contar_chiste():
    nombre = voz.init()
    nombre.setProperty('rate', 150)
    nombre.setProperty('voice', r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-MX_ZIRA_11.0')
    chiste = "Doctor, doctor, tengo miedo a las hojas sueltas. Tranquilo, vamos paso a paso."
    nombre.say("Te voy a contar un chiste" + chiste)
    nombre.runAndWait()


def busqueda():
    global comando
    nombre = voz.init()
    nombre.setProperty('rate', 150)
    nombre.setProperty('voice', r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-MX_ZIRA_11.0')
    palabras = comando.split(' ')
    posicion = palabras.index('Busca')
    texto = " ".join(palabras[posicion + 1:])

    nombre.say("Buscando " + texto)
    nombre.runAndWait()

    consulta = urllib.parse.quote(texto)
    sub.call("start chrome.exe https://www.google.com/search?q=" + consulta, shell=True)


def reiniciar_computadora():
    nombre = voz.init()
    nombre.setProperty('rate', 150)
    nombre.setProperty('voice', r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-MX_ZIRA_11.0')
    nombre.say("Reiniciando tu lap")
    nombre.runAndWait()
    sub.call("shutdown /r /t 0", shell=True)


def limpiar_temporales():
    nombre = voz.init()
    nombre.setProperty('rate', 150)
    nombre.setProperty('voice', r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-MX_ZIRA_11.0')
    nombre.say("Limpiando tu lap")
    nombre.runAndWait()
    sub.call("del /s /q C:\\Windows\\Temp\\*", shell=True)
    sub.call("del /s /q C:\\Windows\\Prefetch\\*", shell=True)
    sub.call("del /s /q %temp%\\*", shell=True)


def vaciar_papelera():
    nombre = voz.init()
    nombre.setProperty('rate', 150)
    nombre.setProperty('voice', r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-MX_ZIRA_11.0')
    nombre.say("Vaciando la papelera")
    nombre.runAndWait()
    sub.call("powershell -Command Clear-RecycleBin -Force", shell=True)

r = sr.Recognizer()
with sr.Microphone() as source:
    print("Ordena: ")
    audio = r.listen(source)
try:
    comando = r.recognize_google(audio, language='es-MX')
    print("Creo que dijistes: " + comando)
    interpretar(comando)
except sr.UnknownValueError:
    print("eh?")
