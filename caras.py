import cv2
from matplotlib import pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parent
IMAGENES = BASE / "Imagenes"

cara_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
ojo_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
sonrisa_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')

img = cv2.imread(str(IMAGENES / 'referencia_sonrisa.jpg'))
if img is None:
    raise SystemExit(f"No se pudo leer la imagen: {IMAGENES / 'referencia_sonrisa.jpg'}")
convertir_gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
caras = cara_cascade.detectMultiScale(convertir_gris, 1.4, 5)
ojos = ojo_cascade.detectMultiScale(convertir_gris, 1.24, 5)
sonrisa = sonrisa_cascade.detectMultiScale(convertir_gris, 11.8, 6)

for(x,y,w,h) in caras:
    cv2.rectangle(img, (x,y), (x+w,y+h), (255,0,0), 2)

for(x,y,w,h) in ojos:
    cv2.rectangle(img, (x,y), (x+w,y+h), (0,255,0), 2)

for(x,y,w,h) in sonrisa:
    cv2.rectangle(img, (x,y), (x+w,y+h), (0,0,255), 2)

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
plt.imshow(img_rgb)
plt.show()