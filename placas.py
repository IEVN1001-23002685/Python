import cv2
from pathlib import Path

BASE = Path(__file__).resolve().parent
IMAGENES = BASE / "Imagenes"

placas = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_russian_plate_number.xml')

img = cv2.imread(str(IMAGENES / 'placas.jpg'))
if img is None:
    raise SystemExit(f"No se pudo leer la imagen: {IMAGENES / 'placas.jpg'}")
convertir_gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

placas_autos = placas.detectMultiScale(convertir_gris, 1.2, 5)

for(x,y,w,h) in placas_autos:
    cv2.rectangle(img, (x,y), (x+w,y+h), (255,0,0), 2)
    desenfoque = convertir_gris[y:y+h, x:x+w]
    desenfoque = cv2.blur(desenfoque, ksize=(50,50))
    convertir_gris[y:y+h, x:x+w] = desenfoque

cv2.imshow('nombre', convertir_gris)
if cv2.waitKey(0) & 0xFF == ord('x'):
    cv2.destroyAllWindows()