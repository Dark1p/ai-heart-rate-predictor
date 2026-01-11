#!/usr/bin/env python3
"""
Streaming Data Example
Demonstrates how to process continuous data streams with the AI model.
"""

import time
import random
from ai_model import SimpleAIModel

def simulated_sensor_stream():
    """Simulate a continuous stream of sensor data."""
    print("🎯 Starting simulated sensor data stream...")

    # Base values similar to your MAX30102 sensor
    base_spo2 = 87.5
    base_red = 200000
    base_ir = 220000

    reading_count = 0
    while True:
        # Simulate realistic sensor variations
        spo2 = base_spo2 + random.uniform(-0.2, 0.2)
        red_led = base_red + random.randint(-1000, 1000)
        ir_led = base_ir + random.randint(-1000, 1000)

        # Occasionally simulate activity (higher heart rate)
        if random.random() < 0.1:  # 10% chance
            spo2 -= 0.5  # SpO2 drops during activity
            red_led += 5000  # LED readings increase
            ir_led += 5000

        sensor_data = [spo2, red_led, ir_led]
        reading_count += 1

        print(f"📡 Stream #{reading_count}: SpO2={spo2:.2f}%, Red={red_led:.0f}, IR={ir_led:.0f}")

        yield sensor_data
        time.sleep(0.5)  # 2 readings per second

def keyboard_interrupt_handler():
    """Handle keyboard interrupts gracefully."""
    print("\n⏹️  Stopping data stream...")

def main():
    print("🚀 AI Model Streaming Data Example")
    print("=" * 50)

    # Create and train model
    ai = SimpleAIModel()

    print("Loading training data...")
    training_data, target_data = ai.load_sensor_log_data("message.txt")

    if not training_data:
        print("❌ No training data found!")
        return

    print("Training model...")
    ai.train(training_data, target_data)

    print("\n" + "=" * 50)
    print("🎯 STARTING REAL-TIME HEART RATE MONITORING")
    print("=" * 50)
    print("💓 Processing live sensor data stream...")
    print("📊 Predictions update every 0.5 seconds")
    print("🛑 Press Ctrl+C to stop")
    print("=" * 50)

    try:
        # Start processing the stream
        ai.is_monitoring = True  # Enable monitoring
        ai.process_streaming_data(simulated_sensor_stream)

    except KeyboardInterrupt:
        keyboard_interrupt_handler()

    # Show final statistics
    recent_preds = ai.get_recent_predictions(10)
    if recent_preds:
        print(f"\n📈 Final Statistics (last {len(recent_preds)} readings):")
        predictions = [p['prediction'] for p in recent_preds]
        avg_bpm = sum(predictions) / len(predictions)
        min_bpm = min(predictions)
        max_bpm = max(predictions)

        print(f"   Average BPM: {avg_bpm:.1f}")
        print(f"   Range: {min_bpm:.1f} - {max_bpm:.1f} BPM")
        print(f"   Total predictions: {len(ai.prediction_history)}")

    print("\n✅ Streaming example completed!")

if __name__ == "__main__":
    main()