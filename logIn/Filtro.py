import cv2
import imutils
import sys
import os

direccion = os.path.dirname(os.path.abspath(__file__))
ruta = sys.argv[1]

ruta_imagen = os.path.join(direccion, "static", "images", "mascaras", ruta)

camara = cv2.VideoCapture(0, cv2.CAP_DSHOW)
boina = cv2.imread(ruta_imagen, cv2.IMREAD_UNCHANGED)
detector_cara = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

while True:
    ret, frame = camara.read()

    if not ret:
        break

    frame = imutils.resize(frame, 1250)
    cara = detector_cara.detectMultiScale(frame, 1.3, 5)

    for (x, y, w, h) in cara:
        boina_redimension = imutils.resize(boina, int(w * 1.4))
        alto_boina, ancho_boina = boina_redimension.shape[:2]

        #Menos se mueve a la derecha
        x_inicio = x - int(w * 0.21)
        #Menos se mueve hacia abajo
        y_inicio = y - int(h * 0.20)

        if x_inicio < 0:
            x_inicio = 0

        if y_inicio < 0:
            y_inicio = 0

        x_fin = x_inicio + ancho_boina
        y_fin = y_inicio + alto_boina

        if x_fin > frame.shape[1]:
            ancho_boina = frame.shape[1] - x_inicio
            boina_redimension = boina_redimension[:, :ancho_boina]

        if y_fin > frame.shape[0]:
            alto_boina = frame.shape[0] - y_inicio
            boina_redimension = boina_redimension[:alto_boina, :]

        if alto_boina <= 0 or ancho_boina <= 0:
            continue

        region = frame[y_inicio:y_inicio + alto_boina, x_inicio:x_inicio + ancho_boina]

        boina_rgb = boina_redimension[:, :, :3]
        alfa = boina_redimension[:, :, 3] / 255.0
        alfa = cv2.merge([alfa, alfa, alfa])

        resultado = (boina_rgb * alfa + region * (1 - alfa)).astype("uint8")

        frame[y_inicio:y_inicio + alto_boina, x_inicio:x_inicio + ancho_boina] = resultado

    cv2.imshow("Filtro", frame)
    if cv2.waitKey(30) & 0xFF == 27:
        break

camara.release()
cv2.destroyAllWindows()