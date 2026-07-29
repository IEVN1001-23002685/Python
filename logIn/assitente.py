import urllib
import subprocess
import sys
import pyautogui as auto
import os

def interpretar(comando):
    comando = comando.lower()

    productos = {
        "ronaldo": "$599",
        "calavera": "$899",
        "capo": "$749",
        "clooney": "$799",
        "hh": "$699",
        "killer": "$849",
        "michael": "$899",
        "salinas": "$799",
        "suarez": "$749",
        "wolverine": "$999"
    }

    if "precio" in comando:
        for producto in productos:
            if producto in comando:
                return f"El precio de la mascara {producto} es {productos[producto]}"
        return "Ese prodcuto no existe"
    elif "probar" in comando and "ronaldo" in comando:
        return filtro_ronaldo()

    elif "probar" in comando and "calavera" in comando:
        return filtro_calavera()

    elif "probar" in comando and "wolverine" in comando:
        return filtro_wolverine()

    elif "probar" in comando and "capo" in comando:
        return filtro_capo()

    elif "probar" in comando and "clooney" in comando:
        return filtro_clooney()

    elif "probar" in comando and "hh" in comando:
        return filtro_hh()

    elif "probar" in comando and "killer" in comando:
        return filtro_killer()

    elif "probar" in comando and "michael" in comando:
        return filtro_michael()

    elif "probar" in comando and "salinas" in comando:
        return filtro_salinas()

    elif "probar" in comando and "suarez" in comando:
        return filtro_suarez()
    else:
        return "No entendi el comando"

def filtro_ronaldo():
    direccion = os.path.dirname(os.path.abspath(__file__))
    ruta_script = os.path.join(direccion, "Filtro.py")
    subprocess.run([sys.executable, ruta_script, "Ronaldo.png"])
    return "Probando máscara Ronaldo"

def filtro_calavera():
    direccion = os.path.dirname(os.path.abspath(__file__))
    ruta_script = os.path.join(direccion, "Filtro.py")
    subprocess.run([sys.executable, ruta_script, "Calavera.png"])
    return "Probando máscara Calavera"

def filtro_wolverine():
    direccion = os.path.dirname(os.path.abspath(__file__))
    ruta_script = os.path.join(direccion, "Filtro.py")
    subprocess.run([sys.executable, ruta_script, "Wolverine.png"])
    return "Probando máscara Wolverine"

def filtro_capo():
    direccion = os.path.dirname(os.path.abspath(__file__))
    ruta_script = os.path.join(direccion, "Filtro.py")
    subprocess.run([sys.executable, ruta_script, "Capo.png"], check=True)
    return "Probando máscara Capo"

def filtro_clooney():
    direccion = os.path.dirname(os.path.abspath(__file__))
    ruta_script = os.path.join(direccion, "Filtro.py")
    subprocess.run([sys.executable, ruta_script, "Clooney.png"], check=True)
    return "Probando máscara Clooney"

def filtro_hh():
    direccion = os.path.dirname(os.path.abspath(__file__))
    ruta_script = os.path.join(direccion, "Filtro.py")
    subprocess.run([sys.executable, ruta_script, "Hh.png"], check=True)
    return "Probando máscara Hh"

def filtro_killer():
    direccion = os.path.dirname(os.path.abspath(__file__))
    ruta_script = os.path.join(direccion, "Filtro.py")
    subprocess.run([sys.executable, ruta_script, "Killer.png"], check=True)
    return "Probando máscara Killer"

def filtro_michael():
    direccion = os.path.dirname(os.path.abspath(__file__))
    ruta_script = os.path.join(direccion, "Filtro.py")
    subprocess.run([sys.executable, ruta_script, "Michae.png"], check=True)
    return "Probando máscara Michael"

def filtro_salinas():
    direccion = os.path.dirname(os.path.abspath(__file__))
    ruta_script = os.path.join(direccion, "Filtro.py")
    subprocess.run([sys.executable, ruta_script, "Salinas.png"], check=True)
    return "Probando máscara Salinas"

def filtro_suarez():
    direccion = os.path.dirname(os.path.abspath(__file__))
    ruta_script = os.path.join(direccion, "Filtro.py")
    subprocess.run([sys.executable, ruta_script, "Suarez.png"], check=True)
    return "Probando máscara Suarez"    

if __name__ == "__main__":
    print("Escribe una orden")
    comando_usuario = input("Ordene emperador")
    print(interpretar(comando_usuario))
