# Python - Visión por Computadora y Asistente de Voz

Sistema de visión por computadora con reconocimiento facial, detección de objetos y asistente de voz, desplegado con Docker Compose.

## Servicios

| Servicio | Descripción | Puerto |
|---|---|---|
| `flask-webapp` | Aplicación web Flask con login | 5000 |
| `vision-estatica` | Procesamiento de imágenes estáticas | - |
| `vision-camara` | Procesamiento de video en tiempo real | - |
| `entrenamiento` | Entrenamiento de cascadas Haar | - |

## Requisitos

- Docker y Docker Compose
- WSL (si estás en Windows)

## Instalación

```bash
docker compose up -d
```

## Uso local (sin Docker)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Estructura

```
├── packages/              # Dockerfiles por servicio
├── Haarcascade/           # Cascadas Haar pre-entrenadas
├── ASRG_HAAR/             # Modelos entrenados
├── Imagenes/              # Imágenes de prueba
├── logIn/                 # Módulo de login
├── docker-compose.yml
└── requirements.txt
```
