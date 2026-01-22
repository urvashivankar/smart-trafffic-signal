from flask import Flask, render_template, jsonify
import json
import os
import time

app = Flask(__name__)

# Path to the shared status file
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATUS_FILE = os.path.join(BASE_DIR, 'data', 'status.json')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/status')
def get_status():
    """Reads the JSON file updated by the main OpenCV script."""
    try:
        if os.path.exists(STATUS_FILE):
            with open(STATUS_FILE, 'r') as f:
                data = json.load(f)
            return jsonify(data)
        else:
            return jsonify({'error': 'System not running', 'lanes': []})
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/api/logs')
def get_logs():
    """Reads the CSV log to show recent history."""
    log_path = os.path.join(BASE_DIR, 'logs', 'traffic_data.csv')
    logs = []
    if os.path.exists(log_path):
        import pandas as pd
        try:
            df = pd.read_csv(log_path)
            # Get last 10 entries
            logs = df.tail(10).to_dict(orient='records')
        except:
            pass
    return jsonify(logs)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
