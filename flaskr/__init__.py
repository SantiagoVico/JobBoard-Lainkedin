import os

from flask import jsonify, flash, Flask, request,render_template, redirect
import mysql.connector
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()
con=mysql.connector.connect(
    host='127.0.0.1',
    user='frapps',
    password='passwd123',
    database='lainkedin'
)

def create_app(test_config=None):
    # create and configure the app
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY='dev',
        DATABASE=os.path.join(app.instance_path, 'flaskr.sqlite'),
    )

    if test_config is None:
        # load the instance config, if it exists, when not testing
        app.config.from_pyfile('config.py', silent=True)
    else:
        # load the test config if passed in
        app.config.from_mapping(test_config)

    # ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    @app.route('/')
    def home():
        return render_template('home.html')
    
    @app.route('/login', methods=['GET','POST'])
    #token jwt : https://www.geeksforgeeks.org/python/using-jwt-for-user-authentication-in-flask/
    def login():
        if request.method=='POST':
            firstname=request.form.get('firstNameInput')
            lastname=request.form.get('lastNameInput')
            password=request.form.get('passwordInput')
            email=request.form.get('mailInput')
            confirm=request.form.get('confirmPasswordInput')
            signupbutton = request.form.get('signUp')
            try:
                if firstname!= "" and lastname!="" and email!="" and password!="":
                    hashed_password = bcrypt.generate_password_hash(password).decode()
                    if con:
                        cursor=con.cursor()
                        id = (firstname,lastname,email,hashed_password)

                        check_exist = """SELECT * FROM user WHERE email=%s;"""
                        cursor.execute(check_exist, (id[2],))
                        exist = cursor.fetchall()
                        
                        if (exist == [] and confirm == password) :
                            insert_query="""INSERT INTO user (name,lastname,email,password) VALUES(%s,%s,%s,%s)"""
                            cursor.execute(insert_query, id)
                            con.commit()
                            cursor.close()
                            return redirect("http://127.0.0.1:5000/")
                        elif (exist!= []) :
                            flash("Email already exists!")
                        elif(confirm!=password) :
                            flash("password don't match")
                    else :
                        return jsonify({"message":"Failed to connect to database"}),500
                
                else:
                    jsonify({"error":"Username and password are required"}),400
            except Exception as e :
                print("Error:",e)
                jsonify({"error":"Internal server"}),500
        
        return render_template('login.html')
        
    @app.route('/admin', methods=['GET','POST'])
    def admin() :
        return render_template('admin.html')
    
    @app.route('/company', methods=['GET','POST'])
    def company() :
        if request.method=='POST':
            firstname=request.form.get('firstNameInput')
            lastname=request.form.get('lastNameInput')
            password=request.form.get('passwordInput')
            email=request.form.get('mailInput')
            confirm=request.form.get('confirmPasswordInput')
            signupbutton = request.form.get('signUp')
            try:
                if firstname!= "" and lastname!="" and email!="" and password!="":
                    hashed_password = bcrypt.generate_password_hash(password).decode()
                    if con:
                        cursor=con.cursor()
                        id = (firstname,lastname,email,hashed_password)

                        check_exist = """SELECT * FROM user WHERE email=%s;"""
                        cursor.execute(check_exist, (id[2],))
                        exist = cursor.fetchall()
                        
                        if (exist == [] and confirm == password) :
                            insert_query="""INSERT INTO user (name,lastname,email,password) VALUES(%s,%s,%s,%s)"""
                            cursor.execute(insert_query, id)
                            con.commit()
                            cursor.close()
                            return redirect("http://127.0.0.1:5000/")
                        elif (exist!= []) :
                            flash("Email already exists!")
                        elif(confirm!=password) :
                            flash("password don't match")
                    else :
                        return jsonify({"message":"Failed to connect to database"}),500
                
                else:
                    jsonify({"error":"Username and password are required"}),400
            except Exception as e :
                print("Error:",e)
                jsonify({"error":"Internal server"}),500
        return render_template('entreprise.html')

    if __name__ == '__main__':
        app.run()

    return app

