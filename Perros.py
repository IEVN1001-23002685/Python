import cv2
from matplotlib import pyplot
from pathlib import Path

BASE = Path(__file__).resolve().parent
IMAGENES = BASE / "Imagenes"
CASCADAS = BASE / "Haarcascade"

gato = cv2.CascadeClassifier(str(CASCADAS / 'mydogdetector.xml'))
imagen = cv2.imread(str(IMAGENES / 'perros.jpg'))
if imagen is None:
    raise SystemExit(f"No se pudo leer la imagen: {IMAGENES / 'perros.jpg'}")
gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
caraGato = gato.detectMultiScale(gris, 1.41, 1, 75)
for (x,y,w,h) in caraGato:
    imagen = cv2.rectangle(imagen,(x,y),(x+w,y+h),(0,255,0),2)
p,l,m = cv2.split(imagen)
imagen = cv2.merge([m,l,p])
pyplot.imshow(imagen)
pyplot.show()