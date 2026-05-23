import requests
import random
import time

# Cambia esto por la URL donde esté corriendo tu API
API_URL = "http://localhost:8000"

# Cambia esto por el ID de un equipo real de tu base de datos
EQUIPO_ID = "6a118b7616bcfebccda67225"

def generar_telemetria():
    return {
        "equipo_id": EQUIPO_ID,
        "cpu_porcentaje": round(random.uniform(10, 99), 2),
        "ram_porcentaje": round(random.uniform(10, 99), 2),
        "disco_porcentaje": round(random.uniform(10, 99), 2),
        "temperatura": round(random.uniform(35, 90), 2)
    }

def enviar_telemetria():
    datos = generar_telemetria()
    try:
        response = requests.post(f"{API_URL}/telemetria", json=datos)
        if response.status_code == 200:
            print(f"✅ Telemetría enviada — CPU: {datos['cpu_porcentaje']}% | RAM: {datos['ram_porcentaje']}% | Disco: {datos['disco_porcentaje']}%")
            if datos['cpu_porcentaje'] > 80:
                print(f"   ⚠️  Alerta generada: CPU al {datos['cpu_porcentaje']}%")
            if datos['ram_porcentaje'] > 85:
                print(f"   ⚠️  Alerta generada: RAM al {datos['ram_porcentaje']}%")
            if datos['disco_porcentaje'] > 90:
                print(f"   ⚠️  Alerta generada: DISCO al {datos['disco_porcentaje']}%")
        else:
            print(f"❌ Error: {response.status_code}")
    except Exception as e:
        print(f"❌ No se pudo conectar: {e}")

print("🚀 Agente de telemetría iniciado. Enviando datos cada 5 segundos...")
print("   Pulsa Ctrl+C para detener\n")

while True:
    enviar_telemetria()
    time.sleep(5)