import cv2
from matplotlib import pyplot
from pathlib import Path

BASE = Path(__file__).resolve().parent
IMAGENES = BASE / "Imagenes"
CASCADAS = BASE / "Haarcascade"

gato = cv2.CascadeClassifier(str(CASCADAS / 'mycatdetector2.xml'))
perro = cv2.CascadeClassifier(str(CASCADAS / 'mydogdetector.xml'))
imagen = cv2.imread(str(IMAGENES / 'gatoYperro.jpg'))
if imagen is None:
    raise SystemExit(f"No se pudo leer la imagen: {IMAGENES / 'gatoYperro.jpg'}")
gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

caraGato = gato.detectMultiScale(gris, 1.30, 5, 75)
for (x,y,w,h) in caraGato:
    imagen = cv2.rectangle(imagen,(x,y),(x+w,y+h),(0,255,0),2)

caraPerro = perro.detectMultiScale(gris, 2.10, 4, 90)
for (x,y,w,h) in caraPerro:
    imagen = cv2.rectangle(imagen,(x,y),(x+w,y+h),(255,0,0),2)

p,l,m = cv2.split(imagen)
imagen = cv2.merge([m,l,p])
pyplot.imshow(imagen)
pyplot.show()