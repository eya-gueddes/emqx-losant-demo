import time
import random
import json
import paho.mqtt.client as mqtt

# ==================== CONFIGURATION ====================
BROKER = "localhost"
PORT = 1883
USERNAME = "sensor_user"
PASSWORD = "sensor_pass"

TOPIC_DATA = "sensor/temp_sensor_001/data"
TOPIC_COMMAND = "command/temp_sensor_001"

# Variables globales
temperature_base = 25.0
humidity_base = 60.0
status = "normal"


# ==================== CALLBACKS ====================

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Connecté à EMQX")
        print(f"   📍 Dashboard: http://localhost:1880/ui")
        client.subscribe(TOPIC_COMMAND)
        print(f"   📡 Écoute des commandes...")
    else:
        print(f"❌ Erreur connexion: {rc}")


def on_message(client, userdata, msg):
    global temperature_base, humidity_base, status

    try:
        payload = json.loads(msg.payload.decode())
        command = payload.get('command')

        print(f"\n📩 Commande: {command}")

        if command == 'set_alert':
            status = 'alerte'
            temperature_base = 28.0
            humidity_base = 75.0
            print(f"   🚨 ALERTE activée (temp → {temperature_base}°C)")

        elif command == 'set_normal':
            status = 'normal'
            temperature_base = 25.0
            humidity_base = 60.0
            print(f"   ✅ NORMAL activé (temp → {temperature_base}°C)")

    except Exception as e:
        print(f"❌ Erreur: {e}")


# ==================== CONNEXION ====================

client = mqtt.Client(client_id="temp_sensor_001")
client.username_pw_set(USERNAME, PASSWORD)
client.on_connect = on_connect
client.on_message = on_message

print("🚀 Démarrage capteur EMQX")
print("=" * 60)

try:
    client.connect(BROKER, PORT, 60)
    client.loop_start()
    time.sleep(2)

    print("\n📊 Envoi des données (Ctrl+C pour arrêter)")
    print("-" * 60)

    compteur = 0

    while True:
        compteur += 1

        # Générer données
        temperature = round(temperature_base + random.uniform(-2, 2), 2)
        humidity = round(humidity_base + random.uniform(-5, 5), 2)

        # Payload
        payload = {
            "device_id": "temp_sensor_001",
            "temperature": temperature,
            "humidity": humidity,
            "status": status,
            "timestamp": int(time.time())
        }

        # Publier
        client.publish(TOPIC_DATA, json.dumps(payload), qos=1)

        # Affichage
        print(f"[{time.strftime('%H:%M:%S')}] #{compteur} → {temperature}°C | {humidity}% | {status}")

        time.sleep(5)

except KeyboardInterrupt:
    print("\n\n⏹️  Arrêt...")
finally:
    client.loop_stop()
    client.disconnect()
    print("✅ Déconnecté")
    print("=" * 60)