from flask import Flask, request, jsonify
import json

app = Flask(__name__)

# Load data from JSON file
def load_data():
    with open('data.json', 'r') as file:
        return json.load(file)

data_store = load_data()

@app.route('/data', methods=['GET'])
def display_data():
    # Get ID from URL query string
    user_id = request.args.get('id')
    
    # Look up data by ID
    if user_id in data_store:
        return jsonify(data_store[user_id]), 200
    else:
        return jsonify({'error': 'ID not found'}), 404

@app.route('/data/all', methods=['GET'])
def display_all_data():
    # Return all data
    return jsonify(list(data_store.values())), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)