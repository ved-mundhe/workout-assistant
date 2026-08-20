from flask import Flask, jsonify, request
from flask_cors import CORS
from pymongo import MongoClient
from datetime import datetime
from dotenv import load_dotenv
import os
from dateutil import parser  

load_dotenv()
app = Flask(__name__)
CORS(app, allow_headers=["Content-Type"])



MONGO_URI = os.getenv('MONGO_URI')
client = MongoClient(MONGO_URI)
try:
    print("Connected to MongoDB:", client.server_info())
except Exception as e:
    print("Failed to connect to MongoDB:", e)
    raise e
db = client['EDI_db']
collection = db["workout_data"]

@app.route('/add', methods=['POST'])
def add_data():
    data = request.json
    workout = {
        "workout_name": data["workout_name"],
        "date_time": parser.parse(data["date_time"]),
        "duration": data["duration"],
        "reps": data["reps"],
        "avg_spo2": data["avg_spo2"],
        "avg_bp": data["avg_bp"],
        "avg_heart_rate": data["avg_heart_rate"],
        "calories_burnt": data["calories_burnt"]
    }
    result = collection.insert_one(workout)
    return jsonify({"message": "Data inserted", "id": str(result.inserted_id)})


# Get all tasks (admin mode only, enforced in frontend)
@app.route('/extract', methods=['GET'])
def Extract():
    try:
        tasks = list(collection.find({}, {'_id': 0}))
        return jsonify(tasks), 200
    except Exception as e:
         return jsonify({"message": "Failed to fetch tasks", "error": str(e)}), 500



if __name__ == '__main__':
    app.run(debug=True)

