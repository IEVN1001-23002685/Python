import cv2
import os
import imutils

data = 'n'
if not os.path.exists(data):
    os.makedirs(data)

camara = cv2.VideoCapture(0, cv2.CAP_DSHOW)

x1, y1 = 190, 80
x2, y2 = 450, 398

contador = 0
frame_id = 0

while True:
    retrato, frame = camara.read()
    if not retrato:
        break

    cuadro = frame.copy()

    # Dibujar recuadro guía
    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

    # Mostrar ventana
    cv2.imshow('Capturas', frame)

    # Guardar automáticamente cada 5 frames
    if frame_id % 5 == 0:
        objeto = cuadro[y1:y2, x1:x2]
        objeto = imutils.resize(objeto, 48)
        cv2.imwrite(f"{data}/objeto_{contador}.png", objeto)
        print(f"Guardado: objeto_{contador}.png")
        contador += 1

    frame_id += 1

    # Salir con tecla ESC
    if cv2.waitKey(1) == 27:
        break

camara.release()
cv2.destroyAllWindows()
