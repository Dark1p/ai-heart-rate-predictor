#!/usr/bin/env python3
"""
Real-time AI Model API Server
Run this script to start a web API for real-time heart rate predictions.
"""

import time
from ai_model import SimpleAIModel

def main():
    # Create and train the model
    ai = SimpleAIModel()

    print("Loading sensor training data...")
    training_data, target_data = ai.load_sensor_log_data("message.txt")

    if training_data and target_data:
        print("Training model...")
        ai.train(training_data, target_data)

        print("\n" + "="*50)
        print("🚀 AI HEART RATE PREDICTION API SERVER")
        print("="*50)
        print("📊 Model trained on 63 sensor data points")
        print("💓 Predicts BPM from SpO2, Red LED, IR LED sensors")
        print("🌐 API Endpoints:")
        print("   POST /predict - Make prediction")
        print("   GET  /health  - Health check")
        print("="*50)

        # Start the API server (this will block)
        ai.create_api_endpoint(host='localhost', port=8080)
    else:
        print("❌ Failed to load training data")

if __name__ == "__main__":
    main()