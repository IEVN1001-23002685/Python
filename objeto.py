import cv2

camara = cv2.VideoCapture(0)
objeto_cascade = cv2.CascadeClassifier('Haarcascade/cascade.xml')

while True:
    _, img = camara.read()
    gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    objeto = objeto_cascade.detectMultiScale(gris,4,91, 0, (70,78))

    for (x, y, w, h) in objeto:
        img = cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
    cv2.imshow('Caras', img)
    k = cv2.waitKey(30)
    if k == 27:
        break
camara.release()
cv2.destroyAllWindows()
