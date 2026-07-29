from flask import Flask, render_template, request, redirect, url_for
import cv2
import os
import subprocess
import sys
from matplotlib import pyplot
from mtcnn.mtcnn import MTCNN
from assitente import interpretar

app = Flask(__name__)

def guardar_rostro(nombre_usuario):
    # capturar el rostro usando la camara
    cap = cv2.VideoCapture(0)
    while True:
        ret, frame = cap.read()
        cv2.imshow('Captura de rostro', frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break
        cv2.imwrite(f"{nombre_usuario}.jpg", frame)
        cap.release()
        cv2.destroyAllWindows()
        return f"{nombre_usuario}.jpg"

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
    nombre_usuario = request.form["username"]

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
            if f"{nombre_usuario}.jpg" in os.listdir():

                img_reg = cv2.imread(f"{nombre_usuario}.jpg", 0)
                img_login = cv2.imread(img_login_path, 0)

                orb = cv2.ORB_create()
                kpa, descr_a = orb.detectAndCompute(img_reg, None)
                kpb, descr_b = orb.detectAndCompute(img_login, None)

                comp = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
                matches = comp.match(descr_a, descr_b)

                regiones_similares = [m for m in matches if m.distance < 70]
                similitud = len(regiones_similares) / len(matches) if matches else 0

                os.remove(img_login_path)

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
    app.run(debug=True)
