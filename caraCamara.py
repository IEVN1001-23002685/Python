import cv2

face_cascade = cv2.CascadeClassifier('Haarcascade/haarcascade_frontalface_default.xml')

camara = cv2.VideoCapture(0)

if not camara.isOpened():
    print("No hay camara")
    exit()
print("Si hay camara")

while True:
    retrato, frame = camara.read()
    if not retrato:
        print("No se leyo la camara")
        break

    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    rotros = face_cascade.detectMultiScale(gris, 1.3, 5, 1, (30, 30))

    for (x, y, w, h) in rotros:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

    cv2.imshow('Haarcascade', frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

camara.release()
cv2.destroyAllWindows()
