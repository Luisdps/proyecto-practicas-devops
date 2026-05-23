# Plataforma de Monitorización de Equipos

API REST para gestión de clientes, equipos y telemetría con generación automática de alertas.

## Stack tecnológico
- **FastAPI** — Backend API REST
- **MongoDB** — Base de datos NoSQL
- **Docker** — Contenedorización
- **Docker Compose** — Orquestación local
- **Kubernetes** — Despliegue
- **JWT** — Autenticación

## Requisitos previos
- Python 3.11+
- Docker Desktop
- Minikube
- kubectl

## Instalación y ejecución local

### 1. Clonar el repositorio
```bash
git clone <url-del-repositorio>
cd proyecto_practicas
```

### 2. Crear entorno virtual
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configurar variables de entorno
```bash
cp .env.example .env
# Edita .env con tu cadena de conexión de MongoDB
```

### 4. Arrancar la API
```bash
uvicorn app.main:app --reload
```

### 5. Acceder a la documentación
- API: http://localhost:8000
- Swagger: http://localhost:8000/docs

## Ejecución con Docker Compose

```bash
docker-compose up --build
```

## Despliegue en Kubernetes

```bash
minikube start --driver=docker
minikube image load proyecto_practicas-api:latest

kubectl apply -f k8s/configmaps/
kubectl apply -f k8s/secrets/
kubectl apply -f k8s/deployments/
kubectl apply -f k8s/services/

minikube service api-service --url
```

## Endpoints principales

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | /clientes | Crear cliente |
| GET | /clientes | Listar clientes |
| PUT | /clientes/{id} | Actualizar cliente |
| DELETE | /clientes/{id} | Eliminar cliente |
| POST | /equipos | Crear equipo |
| GET | /equipos | Listar equipos |
| GET | /clientes/{id}/equipos | Equipos de un cliente |
| POST | /telemetria | Enviar telemetría |
| GET | /alertas/activas | Ver alertas activas |
| PUT | /alertas/{id}/resolver | Resolver alerta |
| GET | /dashboard | Estadísticas generales |
| GET | /health | Estado de la API |

## Umbrales de alertas
- CPU > 80% → Alerta automática
- RAM > 85% → Alerta automática
- Disco > 90% → Alerta automática

## Estructura del proyecto
```
proyecto_practicas/
├── app/
│   ├── routes/        # Endpoints
│   ├── models/        # Esquemas de datos
│   ├── services/      # Lógica de negocio
│   ├── database.py    # Conexión MongoDB
│   └── main.py        # Punto de entrada
├── k8s/
│   ├── deployments/   # Deployments y PVC
│   ├── services/      # Services
│   ├── configmaps/    # Configuración
│   └── secrets/       # Datos sensibles
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```