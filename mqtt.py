import paho.mqtt.client as mqtt
from database import write_temperature, write_tds

#MQTT broker settings
MQTT_BROKER = "192.168.0.18"
MQTT_PORT = 1883

#MQTT topics to subscribe to 
TEMPERATURE_TOPIC = "nodes/fishtank/temperature"
TDS_TOPIC = "nodes/fishtank/ppm"

#this function is called when this backend is connected to the MQTT broker
def on_connect(client, userdata, flags, reason_code, properties):
    print("Connected to MQTT broker")

    # subscribe to topics
    client.subscribe(TEMPERATURE_TOPIC)
    client.subscribe(TDS_TOPIC)

    print("Subscribed to: ",TEMPERATURE_TOPIC, " ", TDS_TOPIC)


# Called when a new MQTT message arrives
def on_message(client, userdata, message):

    # convert MQTT data from bytes to text
    data = message.payload.decode()
    print("Received message:")
    print("Topic:", message.topic)
    print("Data:", data)


    # Temperature message
    if message.topic == TEMPERATURE_TOPIC:
        temperature = float(data)
        print("Temperature:", temperature)
        write_temperature(temperature) #saves to database

    # TDS message
    elif message.topic == TDS_TOPIC:
        ppm = float(data)
        print("PPM:", ppm)
        write_tds(ppm) #saves to database


# create MQTT client
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)


# set callback functions
client.on_connect = on_connect
client.on_message = on_message


# connect to MQTT broker
client.connect(MQTT_BROKER, MQTT_PORT)


# keep the script running and listening for messages
client.loop_forever()