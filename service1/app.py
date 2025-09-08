from flask import Flask, jsonify
from pymongo import MongoClient

app = Flask(__name__)

# Connect to MongoDB
client = MongoClient('mongodb://mongo:27017/')
db = client['mydatabase']
collection = db['mycollection']

@app.route('/')
def index():
    data = list(collection.find({}, {"_id": 0}))  # Fetch data from MongoDB
    return jsonify(data), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
