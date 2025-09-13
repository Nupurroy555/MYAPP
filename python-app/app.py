from flask import Flask, jsonify
from flask_cors import CORS
import psycopg2

app = Flask(__name__)
CORS(app)  # allow frontend to call this API

# PostgreSQL connection
conn = psycopg2.connect(
    dbname="testdb",
    user="postgres",
    password="iloveu@1",
    host="localhost",
    port="5432"
)

@app.route("/")
def home():
    return "Hello from Python + PostgreSQL!"

@app.route("/products")
def get_products():
    cur = conn.cursor()
    cur.execute("SELECT * FROM products")
    rows = cur.fetchall()
    cur.close()
    return jsonify(rows)

if __name__ == "__main__":
    app.run(port=5000)
