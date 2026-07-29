import cv2

camara = cv2.VideoCapture(0)
cara_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
ojo_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
sonrisa_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')

while True:
    _, img = camara.read()
    gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cara = cara_cascade.detectMultiScale(gris, 1.5, 5)
    ojos = ojo_cascade.detectMultiScale(gris, 1.24, 5)
    sonrisa = sonrisa_cascade.detectMultiScale(gris, 7.9, 10)
    for(x,y,w,h) in cara:
        img = cv2.rectangle(img, (x,y), (x+w, y+h), (255,0,0),2)

    for (x, y, w, h) in ojos:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0,255,0),2)

    for (x, y, w, h) in sonrisa:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0,0,255), 2)
    cv2.imshow('Caras', img)
    k = cv2.waitKey(30)
    if k == 27:
        break
camara.release()
cv2.destroyAllWindows()