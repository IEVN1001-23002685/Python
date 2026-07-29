import cv2
from matplotlib import pyplot

gato = cv2.CascadeClassifier('mycatdetector2.xml')
imagen = cv2.imread('cats.bmp')
gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
caraGato = gato.detectMultiScale(gris, 1.42, 3, 75)
for (x,y,w,h) in caraGato:
    imagen = cv2.rectangle(imagen,(x,y),(x+w,y+h),(0,255,0),2)
p,l,m = cv2.split(imagen)
imagen = cv2.merge([m,l,p])
pyplot.imshow(imagen)
pyplot.show()