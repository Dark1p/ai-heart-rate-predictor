import numpy as np
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
import csv
import re

class SimpleAIModel:
    def __init__(self):
        self.model = MLPRegressor(hidden_layer_sizes=(128, 64), max_iter=1000, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False

    def load_sensor_log_data(self, filename):
        """
        Load training data from MAX30102 sensor log file.
        Parses log format: [timestamp][level][component:line]: message
        Extracts BPM, SpO2, Red LED, IR LED values
        Returns: X_data (features), y_data (targets - using BPM as target)
        """
        data_points = []

        try:
            with open(filename, 'r') as file:
                current_point = {}

                for line in file:
                    line = line.strip()
                    if not line:
                        continue

                    # Parse log line format: [16:48:18.164][I][max30102:138]: Published BPM: 89.1
                    match = re.match(r'\[([^\]]+)\]\[([^\]]+)\]\[([^\]]+)\]:\s*(.+)', line)
                    if not match:
                        continue

                    timestamp, level, component, message = match.groups()

                    # Extract BPM
                    bpm_match = re.search(r'Published BPM:\s*([0-9.]+)', message)
                    if bpm_match:
                        current_point['bpm'] = float(bpm_match.group(1))

                    # Extract SpO2
                    spo2_match = re.search(r"'SpO2': Sending state\s+([0-9.]+)", message)
                    if spo2_match:
                        current_point['spo2'] = float(spo2_match.group(1))

                    # Extract Red LED
                    red_match = re.search(r"'Red LED': Sending state\s+([0-9.]+)", message)
                    if red_match:
                        current_point['red_led'] = float(red_match.group(1))

                    # Extract IR LED
                    ir_match = re.search(r"'IR LED': Sending state\s+([0-9.]+)", message)
                    if ir_match:
                        current_point['ir_led'] = float(ir_match.group(1))

                    # If we have all readings for this point, save it
                    if len(current_point) >= 4:  # bpm, spo2, red_led, ir_led
                        data_points.append(current_point.copy())
                        current_point.clear()

            if not data_points:
                print("No valid sensor data found in log file.")
                return [], []

            # Convert to training format
            # Features: [spo2, red_led, ir_led], Target: bpm
            X_data = [[point['spo2'], point['red_led'], point['ir_led']] for point in data_points]
            y_data = [point['bpm'] for point in data_points]

            print(f"Loaded {len(X_data)} sensor data points from {filename}")
            print(f"BPM range: {min(y_data):.1f} - {max(y_data):.1f} (avg: {sum(y_data)/len(y_data):.1f})")
            return X_data, y_data

        except FileNotFoundError:
            print(f"Error: File '{filename}' not found.")
            return [], []
        except Exception as e:
            print(f"Error parsing log file: {e}")
            return [], []

    def load_csv_data(self, filename):
        """
        Load training data from a CSV file.
        Expected format: features... ,target
        Returns: X_data (list of lists), y_data (list)
        """
        X_data = []
        y_data = []

        try:
            with open(filename, 'r') as file:
                reader = csv.reader(file)
                header = next(reader)  # Skip header row

                for row in reader:
                    if len(row) < 2:
                        continue  # Skip empty or invalid rows

                    # Last column is target, rest are features
                    features = [float(x) for x in row[:-1]]
                    target = float(row[-1])

                    X_data.append(features)
                    y_data.append(target)

            print(f"Loaded {len(X_data)} training samples from {filename}")
            return X_data, y_data

        except FileNotFoundError:
            print(f"Error: File '{filename}' not found.")
            return [], []
        except ValueError as e:
            print(f"Error parsing data: {e}")
            return [], []

    def train(self, X_data, y_data):
        """
        Train the model on provided data.
        X_data: Input features (list of lists)
        y_data: Target values (list)
        """
        if not X_data or not y_data:
            print("Error: No training data provided.")
            return

        X_data = np.array(X_data)
        y_data = np.array(y_data)

        # Scale the input data
        X_scaled = self.scaler.fit_transform(X_data)

        # Train the model
        self.model.fit(X_scaled, y_data)
        self.is_trained = True
        print("Model trained successfully!")

    def predict(self, input_data):
        """
        Get a response based on input data.
        input_data: Single input or list of inputs
        """
        if not self.is_trained:
            return "Model not trained yet. Please train the model first."

        # Convert to numpy array and scale
        input_array = np.array(input_data).reshape(1, -1)
        input_scaled = self.scaler.transform(input_array)

        # Make prediction
        prediction = self.model.predict(input_scaled)
        return prediction[0]

    def batch_predict(self, input_data_list):
        """
        Get responses for multiple inputs.
        """
        if not self.is_trained:
            return "Model not trained yet."

        input_array = np.array(input_data_list)
        input_scaled = self.scaler.transform(input_array)
        predictions = self.model.predict(input_scaled)
        return predictions

# Example usage
if __name__ == "__main__":
    # Create model instance
    ai = SimpleAIModel()

    # Method 2: Load sensor log data (heart rate prediction)
    print("Loading sensor data from log file...")
    training_data, target_data = ai.load_sensor_log_data("message.txt")

    if training_data and target_data:
        # Train the model
        print("Training model...")
        ai.train(training_data, target_data)

        # Make predictions
        print("\nMaking predictions:")
        # Test with sample sensor readings: [SpO2, Red LED, IR LED]
        test_input = [87.5, 200000, 220000]
        prediction = ai.predict(test_input)
        print(f"Input: {test_input}")
        print(f"Predicted BPM: {prediction:.1f}")

        # Batch predictions
        print("\nBatch predictions:")
        test_inputs = [
            [87.4, 199500, 221000],  # Within training range
            [87.6, 201000, 222000],  # Within training range
        ]
        predictions = ai.batch_predict(test_inputs)
        for inp, pred in zip(test_inputs, predictions):
            print(f"Input: {inp} -> Predicted BPM: {pred:.1f}")
    else:
        print("Failed to load training data. Please check the file.")