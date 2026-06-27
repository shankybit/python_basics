from flask import Flask, render_template,redirect, url_for, request

from flask_mysqldb import MySQL

app = Flask(__name__)

app.config['MYSQL_HOST'] = "localhost"
app.config['MYSQL_USER'] = "springstudent"
app.config['MYSQL_PASSWORD'] = "springstudent"
app.config['MYSQL_DB'] = "flaskdatab"

mysql = MySQL(app)

@app.route("/")

@app.route("/login", methods=['GET','POST'])
def index():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO users (username, email) VALUES (%s,%s)",(username,email))
        mysql.connection.commit()
        cur.close()
        return render_template("status.html", status="success")
    
    return render_template("index.html")

@app.route("/users")
def users():
    cur = mysql.connection.cursor()
    users = cur.execute("SELECT * FROM users")
    if users > 0:
        userDetails = cur.fetchall()
        return render_template("users.html", userDetails = userDetails)

if __name__ == "__main__":
    app.run(debug=True)