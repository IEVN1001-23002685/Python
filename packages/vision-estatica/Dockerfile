FROM python:3.10-slim

# Instalar dependencias del sistema para OpenCV
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    libgtk-3-dev \
    libcanberra-gtk3-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Instalar dependencias de Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar codigo fuente
COPY *.py ./

# Copiar imagenes de prueba
COPY Imagenes/ ./Imagenes/

# Copiar cascades personalizados
COPY Haarcascade/ ./Haarcascade/

CMD ["python"]
