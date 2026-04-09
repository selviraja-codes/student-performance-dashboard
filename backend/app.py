from flask import Flask, jsonify
from flask_cors import CORS
from models.db import get_db_connection  # ✅ import from models

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return {"message": "Backend running with env config!"}

@app.route('/students')
def get_students():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students LIMIT 50")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)