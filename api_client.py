#!/usr/bin/env python3
"""
API Client for Real-time Heart Rate Predictions
This script demonstrates how to send sensor data to the AI model API.
"""

import time
import random
import requests
import json

def simulate_sensor_data():
    """Simulate realistic MAX30102 sensor readings."""
    # Base values similar to training data
    base_spo2 = 87.5
    base_red = 200000
    base_ir = 220000

    while True:
        # Add realistic variations
        spo2 = base_spo2 + random.uniform(-0.3, 0.3)
        red_led = base_red + random.randint(-3000, 3000)
        ir_led = base_ir + random.randint(-3000, 3000)

        yield [spo2, red_led, ir_led]
        time.sleep(1)  # 1 reading per second

def send_to_api(sensor_data):
    """Send sensor data to the API and get prediction."""
    try:
        url = "http://localhost:8080/predict"
        payload = {
            "spo2": sensor_data[0],
            "red_led": sensor_data[1],
            "ir_led": sensor_data[2]
        }

        response = requests.post(url, json=payload, timeout=2)

        if response.status_code == 200:
            result = response.json()
            return result
        else:
            print(f"❌ API Error: {response.status_code}")
            return None

    except requests.exceptions.RequestException as e:
        print(f"❌ Connection Error: {e}")
        return None

def main():
    print("🚀 AI Heart Rate Prediction API Client")
    print("📡 Connecting to API server at http://localhost:8080")
    print("💓 Sending simulated sensor data...\n")

    # Test health endpoint first
    try:
        health_response = requests.get("http://localhost:8080/health", timeout=2)
        if health_response.status_code == 200:
            health_data = health_response.json()
            print(f"✅ API Health Check: {health_data}")
        else:
            print("❌ API server not responding")
            return
    except:
        print("❌ Cannot connect to API server. Make sure api_server.py is running!")
        return

    print("\n" + "="*60)
    print("REAL-TIME HEART RATE MONITORING")
    print("="*60)

    # Start sending sensor data
    for i, sensor_data in enumerate(simulate_sensor_data()):
        result = send_to_api(sensor_data)

        if result:
            timestamp = time.strftime('%H:%M:%S', time.localtime(result['timestamp']))
            print(f"[{timestamp}] 📊 Sensors: [{sensor_data[0]:.2f}, {sensor_data[1]:.0f}, {sensor_data[2]:.0f}]")
            print(f"           💓 Predicted BPM: {result['prediction']:.1f}")
        else:
            print(f"[{time.strftime('%H:%M:%S')}] ❌ Failed to get prediction")

        print("-" * 40)

        # Stop after 20 readings for demo
        if i >= 19:
            break

    print("\n✅ Demo completed! The API is working correctly.")

if __name__ == "__main__":
    main()