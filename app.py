from flask import Flask,render_template
import mysql.connector

app=Flask(__name__)
DB_CONFIG={
    "host":"localhost",
    "user":"root",
    "password":"root",
    "database":"flask"
}
def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)
@app.route('/user/add')
def add_user():
    conn=get_db_connection()
    cursor=conn.cursor()
    sql="INSERT INTO user VALUES(%s,%s)"
    values=("Nikhil","nikhil123@gmail.com")

    cursor.execute(sql,values)
    conn.commit()
    cursor.close()
    conn.close()

    return "user added successfull"


@app.route('/user/get')
def get_user():
    conn=get_db_connection()
    cursor=conn.coursor()

    cursor.execute("SELECT *FROM user")
    users=cursor.fatchall()

    cursor.close()
    conn.close()

    return str(users)
@app.route('/')
def home():
    return "hello world"

@app.route('/second')
def home1():
    return "second page"

@app.route('/user/<username>')
def users(username):
    return f"<h1> Hello {username} welcome to  programming </h1>"

@app.route('/html')
def html():
    return render_template('form.html')
        

app.run(debug=True)
