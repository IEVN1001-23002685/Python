import cv2

caras = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

img = cv2.imread('rostros.png')
convertir_gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

carasBlur = caras.detectMultiScale(convertir_gris, 1.3, 5)

for (x, y, w, h) in carasBlur:
    cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)
    desenfoque = convertir_gris[y:y+h, x:x+w]
    desenfoque = cv2.blur(desenfoque, ksize=(50, 50))
    convertir_gris[y:y+h, x:x+w] = desenfoque

cv2.imshow('Caras blur', convertir_gris)
if cv2.waitKey(0) & 0xFF == ord('x'):
    cv2.destroyAllWindows()
