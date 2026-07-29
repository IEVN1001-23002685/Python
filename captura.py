import cv2
import os
import imutils

data = 'v'
if not  os.path.exists(data):
    os.makedirs(data)

camara = cv2.VideoCapture(0, cv2.CAP_DSHOW)

x1, y1 = 190, 80
x2, y2 = 450, 398

contador = 0
while True:
    retrato, frame = camara.read()
    if retrato == False:
        break
    cuadro = frame.copy()
    cv2.rectangle(frame, (x1, y1), (x2,y2), (0,255,0),2)

    objeto = cuadro[y1:y2, x1:x2]
    objeto = imutils.resize(objeto, 48)
    k = cv2.waitKey(1)
    if k == 115:
        cv2.imwrite(data + '/img{}.jpg' .format(contador), objeto)
        contador = contador +1
        print('Se capturo la foto' + 'objeto_{}.png' .format(contador))
    cv2.imshow('Capturas', frame)
camara.release()
cv2.destroyAllWindows()