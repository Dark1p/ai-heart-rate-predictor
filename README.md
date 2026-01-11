# AI Heart Rate Prediction Model - Real-Time Data Guide

This guide shows how to implement **Method 5: Real-time Data** with your AI model for live heart rate predictions from MAX30102 sensor data.

## 🚀 Quick Start

### 1. Train Your Model
```python
from ai_model import SimpleAIModel

ai = SimpleAIModel()
training_data, target_data = ai.load_sensor_log_data("message.txt")
ai.train(training_data, target_data)
```

### 2. Choose Your Real-Time Method

## 📡 Method A: File-Based Monitoring

Monitor a continuously updating log file for new sensor readings:

```python
# Start monitoring your sensor log file
ai.start_real_time_monitoring(data_source="file")

# Let it run...
time.sleep(30)  # Monitor for 30 seconds

# Stop monitoring
ai.stop_real_time_monitoring()

# Get recent predictions
recent_predictions = ai.get_recent_predictions(10)
```

## 🔌 Method B: Serial Sensor Connection

Connect directly to your MAX30102 sensor via USB/serial:

```python
# First install: pip install pyserial

# Start monitoring serial port
ai.start_real_time_monitoring(
    data_source="serial",
    port="COM3",        # Windows
    # port="/dev/ttyUSB0",  # Linux/Mac
    baudrate=9600
)

# Monitor for 60 seconds
time.sleep(60)
ai.stop_real_time_monitoring()
```

## 🌐 Method C: Web API Server

Create a REST API for real-time predictions:

```python
# Terminal 1: Start the API server
python api_server.py

# Terminal 2: Send data to API
python api_client.py
```

### API Endpoints:
- `POST /predict` - Send sensor data, get BPM prediction
- `GET /health` - Check server status

### Example API Request:
```python
import requests

# Send sensor data
response = requests.post("http://localhost:8080/predict", json={
    "spo2": 87.5,
    "red_led": 200000,
    "ir_led": 220000
})

prediction = response.json()["prediction"]
print(f"Predicted BPM: {prediction:.1f}")
```

## 📊 Method D: Custom Data Streams

Process data from any streaming source:

```python
def my_data_generator():
    """Your custom data source"""
    while True:
        # Get data from your source (database, MQTT, etc.)
        sensor_data = get_next_sensor_reading()
        yield sensor_data
        time.sleep(1)

# Start processing
ai.process_streaming_data(my_data_generator)
```

## 🔧 Hardware Setup (Serial Method)

### For MAX30102 Sensor:
1. Connect sensor to Arduino/ESP32
2. Upload code that outputs log format:
   ```
   [16:48:18.164][I][max30102:138]: Published BPM: 89.1
   [16:48:18.164][D][sensor:135]: 'SpO2': Sending state 87.53889 %
   ```
3. Connect Arduino to computer via USB
4. Find COM port in Device Manager
5. Run: `ai.start_real_time_monitoring(data_source="serial", port="COM5")`

## 📈 Real-Time Features

### Prediction History
```python
# Get last 20 predictions
history = ai.get_recent_predictions(20)
for pred in history:
    print(f"{pred['timestamp']}: {pred['prediction']:.1f} BPM")
```

### Monitoring Status
```python
print(f"Monitoring active: {ai.is_monitoring}")
print(f"Model trained: {ai.is_trained}")
```

## 🛠️ Installation Requirements

```bash
# Required packages
pip install numpy scikit-learn

# Optional (for different methods)
pip install pyserial      # Serial communication
pip install requests      # API client
pip install flask         # API server
```

## 📋 Troubleshooting

### Serial Connection Issues:
- Check COM port number in Device Manager
- Ensure Arduino is connected and powered
- Verify baud rate matches Arduino code

### API Connection Issues:
- Make sure API server is running (`python api_server.py`)
- Check firewall settings
- Verify correct host/port

### File Monitoring Issues:
- Ensure log file exists and is being updated
- Check file permissions
- Verify log format matches expected pattern

## 🎯 Performance Tips

1. **Training Data Quality**: Use diverse sensor readings for better predictions
2. **Real-time Frequency**: Balance between responsiveness and CPU usage
3. **Error Handling**: Implement try/catch for robust real-time operation
4. **Data Validation**: Check sensor readings are within expected ranges

## 🔄 Integration Examples

### With MQTT (IoT):
```python
import paho.mqtt.client as mqtt

def on_message(client, userdata, msg):
    sensor_data = json.loads(msg.payload)
    prediction = ai.predict(sensor_data)
    print(f"MQTT Prediction: {prediction:.1f} BPM")

mqtt_client = mqtt.Client()
mqtt_client.on_message = on_message
mqtt_client.connect("mqtt.eclipse.org", 1883)
```

### With WebSocket:
```python
import websocket

def on_message(ws, message):
    sensor_data = json.loads(message)
    prediction = ai.predict(sensor_data)
    # Send prediction back via WebSocket
    ws.send(json.dumps({"prediction": prediction}))

ws = websocket.WebSocketApp("ws://localhost:8080/sensor")
ws.on_message = on_message
ws.run_forever()
```

Your AI model now supports real-time heart rate monitoring! Choose the method that best fits your setup.