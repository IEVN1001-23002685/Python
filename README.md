# Python — Visión por Computadora y Asistente de Voz

> Sistema de visión por computadora con reconocimiento facial, detección de objetos mediante cascadas Haar, filtros de augmented reality y asistente de voz, desplegado con Docker Compose.

[![GitHub issues](https://img.shields.io/github/issues/saul-greyna/Python?style=flat-square)](https://github.com/saul-greyna/Python/issues)
[![GitHub stars](https://img.shields.io/github/stars/saul-greyna/Python?style=flat-square)](https://github.com/saul-greyna/Python/stargazers)
[![GitHub license](https://img.shields.io/github/license/saul-greyna/Python?style=flat-square)](https://github.com/saul-greyna/Python/blob/main/LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10-3776ab?logo=python)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.8-5c3ee8?logo=opencv)](https://opencv.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ed?logo=docker)](https://www.docker.com/)

---

## Tabla de contenidos

- [Acerca del proyecto](#acerca-del-proyecto)
- [Servicios](#servicios)
- [Características](#características)
- [Tecnologías](#tecnologías)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Requisitos previos](#requisitos-previos)
- [Instalación](#instalación)
- [Uso](#uso)
- [Scripts individuales](#scripts-individuales)
- [Contribución](#contribución)
- [Licencia](#licencia)

---

## Acerca del proyecto

Proyecto educativo de visión por computadora y asistente de voz desarrollado para el curso IEVN-1001 en UT León. Incluye múltiples módulos de detección de objetos, reconocimiento facial, filtros de augmented reality y un asistente de voz con comandos en español.

---

## Servicios

| Servicio | Descripción | Puerto |
|----------|-------------|--------|
| `flask-webapp` | Aplicación web Flask con login facial, catálogo de mascarillas y chatbot | 5000 |
| `vision-estatica` | Procesamiento de imágenes estáticas (rostros, placas, animales) | — |
| `vision-camara` | Procesamiento de video en tiempo real con cámara | — |
| `entrenamiento` | Entrenamiento de cascadas Haar personalizadas | — |

---

## Características

### Visión por computadora

- **Detección de rostros** — Cascade classifier para rostros, ojos y sonrisas
- **Detección de placas** — Detección y difuminado de placas vehiculares
- **Detección de animales** — Detectores personalizados para gatos y perros
- **Piedra, papel o tijera** — Detección de gestos de mano en tiempo real
- **Difuminado de rostros** — Protección de privacidad en imágenes
- **Filtros AR** — Superposición de mascarillas/máscaras sobre rostros en tiempo real

### Login facial

- **Registro facial** — Captura y almacenamiento de foto facial
- **Login por comparación** — Matching con ORB feature matching (≥95% similitud)
- **Detección MTCNN** — Preprocesamiento con red neuronal para detección de rostros

### Asistente de voz

- **Comandos en español** — YouTube, Google, hora, volumen, reiniciar PC
- **Aplicaciones** — Abrir navegador, correo, portal universitario
- **Utilidades** — Chistes, limpiar archivos temporales, vaciar papelera

---

## Tecnologías

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| Python | 3.10 | Runtime |
| OpenCV | 4.8.1.78 | Visión por computadora |
| OpenCV Contrib | 4.8.1.78 | Entrenamiento de cascadas |
| Flask | 3.0.0 | Framework web |
| MTCNN | 0.1.1 | Detección de rostros (red neuronal) |
| SpeechRecognition | 3.10.1 | Entrada de voz |
| pyttsx3 | 2.90 | Texto a voz (Windows SAPI5) |
| pyautogui | 0.9.54 | Automatización de teclado/ratón |
| Docker Compose | — | Orquestación de servicios |

---

## Estructura del proyecto

```
Python/
├── README.md
├── requirements.txt                # Dependencias globales
├── docker-compose.yml              # 4 servicios Docker
├── Dockerfile.base                 # Imagen base Python 3.10 + OpenCV
│
├── logIn/                          # Aplicación Flask (login facial)
│   ├── app.py                      # Rutas Flask: /registro, /chatbot
│   ├── assitente.py                # Lógica del chatbot
│   ├── Filtro.py                   # Filtros AR en tiempo real
│   ├── templates/
│   │   ├── registro.html           # Página de registro/login
│   │   ├── success.html            # Catálogo + chatbot post-login
│   │   ├── asistente.html          # Asistente independiente
│   │   └── camara.html             # Activación de cámara
│   └── static/images/mascaras/     # 10 PNGs de mascarillas con alpha
│
├── Haarcascade/                    # Cascadas Haar pre-entrenadas
│   ├── haarcascade_eye.xml
│   ├── haarcascade_smile.xml
│   ├── haarcascade_russian_plate_number.xml
│   ├── cascade_papel.xml           # Gesto: papel (custom)
│   ├── cascade_piedra.xml          # Gesto: piedra (custom)
│   ├── cascade_tijera.xml          # Gesto: tijera (custom)
│   ├── mycatdetector2.xml          #Detector de gatos (custom)
│   └── mydogdetector.xml           # Detector de perros (custom)
│
├── ASRG_HAAR/                      # Dataset de entrenamiento
│   ├── configuracion.ini           # Config: 48x58 muestras, 5 etapas
│   ├── pos.lst / pos_samples.vec
│   └── neg.lst
│
├── Imagenes/                       # Imágenes de prueba
│
├── packages/                       # Dockerfiles por servicio
│   ├── flask-webapp/
│   ├── vision-estatica/
│   ├── vision-camara/
│   └── entrenamiento/
│
├── caras.py                        # Detección rostros+ojos+sonrisa (imagen)
├── caras_blur.py                   # Difuminado de rostros (imagen)
├── placas.py                       # Detección de placas + difuminado
├── Gatos.py                        # Detección de gatos (imagen)
├── Perros.py                       # Detección de perros (imagen)
├── PerrosYGatos.py                 # Detección combinada
├── camara.py                       # Cámara: rostros+ojos+sonrisa
├── caraCamara.py                   # Cámara: solo rostros
├── objeto.py                       # Cámara: objeto personalizado
├── ppot.py                         # Cámara: piedra, papel o tijera
├── captura.py                      # Captura manual de imágenes
├── video.py                        # Captura automática cada 5 frames
├── asistente_voz.py                # Asistente de voz (Windows)
└── Asistente.py                    # Asistente de texto simplificado
```

---

## Requisitos previos

- Docker y Docker Compose
- WSL (si estás en Windows)
- Cámara web (para scripts de tiempo real)
- Micrófono (para asistente de voz)

---

## Instalación

### Con Docker (recomendado)

```bash
git clone https://github.com/saul-greyna/Python.git
cd Python
docker compose up -d
```

Acceder a la aplicación Flask en `http://localhost:5000`.

### Sin Docker

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Uso

### Ejecutar scripts individuales

```bash
# Detección de rostros en imagen
python caras.py

# Detección en tiempo real con cámara
python camara.py

# Piedra, papel o tijera
python ppot.py

# Asistente de voz (Windows)
python asistente_voz.py

# Aplicación Flask
python logIn/app.py
```

### Docker Compose

```bash
# Levantar todos los servicios
docker compose up -d

# Ver logs
docker compose logs -f

# Detener
docker compose down
```

**Nota:** Los scripts de cámara requieren X11 forwarding para mostrar ventanas desde Docker.

---

## Scripts individuales

| Script | Entrada | Función |
|--------|---------|---------|
| `caras.py` | Imagen estática | Detección de rostros, ojos y sonrisa |
| `caras_blur.py` | Imagen estática | Difuminado de rostros detectados |
| `placas.py` | Imagen estática | Detección y difuminado de placas vehiculares |
| `Gatos.py` | Imagen estática | Detección de gatos |
| `Perros.py` | Imagen estática | Detección de perros |
| `camara.py` | Cámara en vivo | Rostros + ojos + sonrisa en tiempo real |
| `caraCamara.py` | Cámara en vivo | Solo detección de rostros |
| `objeto.py` | Cámara en vivo | Detección de objeto personalizado |
| `ppot.py` | Cámara en vivo | Piedra, papel o tijera en tiempo real |
| `captura.py` | Cámara en vivo | Captura manual de frames para entrenamiento |
| `video.py` | Cámara en vivo | Captura automática cada 5 frames |
| `asistente_voz.py` | Micrófono | Asistente de voz con comandos en español |

---

## Contribución

Las contribuciones son bienvenidas. Para cambios grandes, por favor abre un issue primero.

1. Haz fork del repositorio
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Haz commit de tus cambios (`git commit -m 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

---

## Licencia

Distribuido bajo la licencia MIT. Consulta `LICENSE` para más información.

---

**Desarrollado por [Saul Greyna](https://github.com/saul-greyna)**
