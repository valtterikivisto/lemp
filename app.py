from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

@app.route('/')
def home():
    conn = mysql.connector.connect (
        host = "localhost",
        user = "exampleuser",
        password = "test",
        database = "exampledb"
    )
    cursor = conn.cursor()
    cursor.execute("SELECT CURRENT_TIME()")
    result = cursor.fetchone()

    cursor.close
    conn.close
    return render_template("index.html", time=result[0])
    

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)