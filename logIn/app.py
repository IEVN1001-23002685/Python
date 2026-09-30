from flask import Flask, render_template, request, redirect, url_for
import cv2
import os
import re
import subprocess
import sys
from pathlib import Path
from matplotlib import pyplot
from mtcnn.mtcnn import MTCNN
from assitente import interpretar

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "capturas"
NOMBRE_VALIDO = re.compile(r"^[A-Za-z0-9_-]{1,32}$")

def nombre_de_usuario(valor):
    if not NOMBRE_VALIDO.match(valor or ""):
        return None
    return valor

def guardar_rostro(nombre_usuario):
    # capturar el rostro usando la camara
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    destino = UPLOAD_DIR / f"{nombre_usuario}.jpg"
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("No se pudo abrir la camara")
    ret, frame = cap.read()
    if not ret or frame is None:
        cap.release()
        raise RuntimeError("No se pudo capturar un fotograma de la camara")
    cv2.imshow('Captura de rostro', frame)
    cv2.waitKey(1)
    cap.release()
    cv2.destroyAllWindows()
    if not cv2.imwrite(str(destino), frame):
        raise RuntimeError("No se pudo guardar la captura")
    return str(destino)

def detectar_y_guardar_cara(img_path):
    detector = MTCNN()
    img = pyplot.imread(img_path)
    resultados = detector.detect_faces(img)

    if resultados:
        x1, y1, ancho, alto = resultados[0]['box']
        x2, y2 = x1 + ancho, y1 + alto
        cara = img[y1:y2, x1:x2]
        cara = cv2.resize(cara, (150, 200), interpolation=cv2.INTER_CUBIC)
        cv2.imwrite(img_path, cara)
        return True
    return False

@app.route("/")
def home():
    return render_template("registro.html")

@app.route("/registro", methods=["GET", "POST"])
def acceso():
    if request.method == "GET":
        return render_template("registro.html")

    accion = request.form.get("action")
    nombre_usuario = request.form.get("username", "")

    if not nombre_de_usuario(nombre_usuario):
        return render_template("registro.html", error="Nombre de usuario no válido"), 400

    if accion == "registro":
        img_path = guardar_rostro(nombre_usuario)

        if detectar_y_guardar_cara(img_path):
            return render_template("registro.html", message="Registro facial exitoso.")
        else:
            os.remove(img_path)
            return render_template("registro.html", error="No se detectó el rostro")

    elif accion == "login":
        img_login_path = guardar_rostro(nombre_usuario + "_LOG")

        if detectar_y_guardar_cara(img_login_path):
            img_registro = UPLOAD_DIR / f"{nombre_usuario}.jpg"

            if img_registro.exists():

                img_reg = cv2.imread(str(img_registro), 0)
                img_login = cv2.imread(img_login_path, 0)

                if img_reg is None or img_login is None:
                    os.remove(img_login_path)
                    return render_template("registro.html", error="No se pudo leer la captura")

                orb = cv2.ORB_create()
                kpa, descr_a = orb.detectAndCompute(img_reg, None)
                kpb, descr_b = orb.detectAndCompute(img_login, None)

                os.remove(img_login_path)

                if descr_a is None or descr_b is None:
                    return render_template("registro.html", error="No se encontraron rasgos faciales")

                comp = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
                matches = comp.match(descr_a, descr_b)

                regiones_similares = [m for m in matches if m.distance < 70]
                similitud = len(regiones_similares) / len(matches) if matches else 0

                if similitud >= 0.95:
                    return render_template("success.html", message=f"Sesión iniciada, similitud:{similitud:.2f}")
                else:
                    return render_template("registro.html", error="No eres tú")

            else:
                os.remove(img_login_path)
                return render_template("registro.html", error="Usuario no registrado")

        else:
            os.remove(img_login_path)
            return render_template("registro.html", error="No se detectó rostro")

@app.route("/chatbot", methods=["POST"])
def chatbot():
    comando = request.form["comando"]
    respuesta = interpretar(comando)
    return render_template("success.html", respuesta=respuesta)

if __name__ == "__main__":
    app.run(
        host=os.environ.get("FLASK_HOST", "127.0.0.1"),
        port=int(os.environ.get("FLASK_PORT", "5000")),
        debug=os.environ.get("FLASK_DEBUG", "0") == "1",
    )
