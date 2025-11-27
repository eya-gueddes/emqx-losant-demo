import time
import random
import json
import paho.mqtt.client as mqtt
import ssl

DEVICE_ID = "6924d1781f3c051030739e3d"
ACCESS_KEY = "904555f7-d817-43cb-8a44-c25f95171e96"
ACCESS_SECRET = "ba30d9ab713c30cecb97704c816a7a93a88e5b83eeb9a40d5473efa7e1f3d1a9"
BROKER = "broker.losant.com"
PORT = 8883

TOPIC_STATE = f"losant/{DEVICE_ID}/state"
TOPIC_COMMAND = f"losant/{DEVICE_ID}/command"

temperature_base = 25.0


def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connecté à Losant ✅")
        client.subscribe(TOPIC_COMMAND)
    else:
        print(f"Erreur connexion: {rc}")


def on_message(client, userdata, msg):
    global temperature_base
    payload = json.loads(msg.payload.decode())
    command_name = payload.get('name')
    command_payload = payload.get('payload', {})

    print(f"\nCommande reçue: {command_name}")

    if command_name == 'change_status':
        status = command_payload.get('status')
        if status == 'alerte':
            temperature_base = 28.0
        else:
            temperature_base = 25.0
        print(f"Status: {status}, Temp base: {temperature_base}°C")


client = mqtt.Client(client_id=DEVICE_ID)
client.username_pw_set(username=ACCESS_KEY, password=ACCESS_SECRET)
client.tls_set(tls_version=ssl.PROTOCOL_TLSv1_2)
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT, 60)
client.loop_start()

print("Simulation démarrée...")

try:
    while True:
        temperature = round(temperature_base + random.uniform(-2, 2), 2)
        humidity = round(random.uniform(40, 70), 2)

        payload = {
            "data": {
                "temperature": temperature,
                "humidity": humidity
            }
        }

        client.publish(TOPIC_STATE, json.dumps(payload))
        print(f"Temp: {temperature}°C | Humidité: {humidity}%")

        time.sleep(5)

except KeyboardInterrupt:
    print("\nArrêt...")
    client.loop_stop()
    client.disconnect()