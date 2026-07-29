import cv2

camara = cv2.VideoCapture(0)

camara.set(3, 640)
camara.set(4, 480)

objeto_cascade = cv2.CascadeClassifier('Haarcascade/cascade_papel.xml')
tijera_cascade = cv2.CascadeClassifier('Haarcascade/cascade_tijera.xml')
piedra_cascade = cv2.CascadeClassifier('Haarcascade/cascade_piedra.xml')

if objeto_cascade.empty():
    print("Error cargando cascade_pa.xml")

while True:
    ret, img = camara.read()
    if not ret:
        break

    gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    objeto = objeto_cascade.detectMultiScale(
        gris,
        scaleFactor=9.12,
        minNeighbors=28,
        minSize=(75, 75)
    )

    tijera = tijera_cascade.detectMultiScale(
        gris,
        scaleFactor=9.8,
        minNeighbors=30,
        minSize=(300, 300)
    )

    piedra = piedra_cascade.detectMultiScale(
        gris,
        scaleFactor=10,
        minNeighbors=5,
        minSize=(100, 100)
    )

    for (x, y, w, h) in objeto:
        cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 2)

    for (x, y, w, h) in tijera:
        cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)

    for (x, y, w, h) in piedra:
        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)

    cv2.imshow('obje', img)

    if cv2.waitKey(30) == 27:
        break

camara.release()
cv2.destroyAllWindows()