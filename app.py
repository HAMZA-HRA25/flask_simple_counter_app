import os
from flask import Flask, jsonify, send_from_directory

# Initialize Flask App
app = Flask(__name__, static_folder='static')

# Define the counter file path
COUNTER_FILE = 'counter.txt'

# Helper function to read the count
def read_count():
    if not os.path.exists(COUNTER_FILE):
        with open(COUNTER_FILE, 'w') as f:
            f.write('0')
        return 0
    with open(COUNTER_FILE, 'r') as f:
        try:
            return int(f.read().strip())
        except (ValueError, TypeError):
            # If file is empty or corrupted, reset to 0
            with open(COUNTER_FILE, 'w') as fw:
                fw.write('0')
            return 0

# Helper function to write the count
def write_count(count):
    with open(COUNTER_FILE, 'w') as f:
        f.write(str(count))

# Task 1: Serve static index.html
@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

# Task 2: GET /count endpoint
@app.route('/count', methods=['GET'])
def get_count():
    count = read_count()
    return jsonify({'count': count})

# Task 3: POST /increment endpoint
@app.route('/increment', methods=['POST'])
def increment_count():
    count = read_count()
    new_count = count + 1
    write_count(new_count)
    return jsonify({'status': 'success', 'new_count': new_count})

if __name__ == '__main__':
    # Initialize counter file if it doesn't exist before starting the app
    read_count()
    app.run(debug=True)
