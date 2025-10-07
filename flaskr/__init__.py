import os

from flask import Flask, render_template, jsonify, request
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
    def login():
        if request.method=='POST':
            firstname=request.form.get('firstNameInput')
            lastname=request.form.get('lastNameInput')
            password=request.form.get('passwordInput')
            email=request.form.get('mailInput')
            
        try:
            if firstname and lastname and email and email:
                hashed_password = bcrypt.generate_password_hash(password).decode()
                if con:
                    cursor=con.cursor()
                    id = (firstname,lastname,email,hashed_password)
                    insert_query="""INSERT INTO user (id_user,name,lastname,contact,password) VALUES(20,%s,%s,%s,%s)"""
                    cursor.execute(insert_query, id)
                    con.commit()
                    cursor.close()
                    return jsonify({"message":"User registered successfully"}),201
                else :
                    return jsonify({"message":"Failed to connect to database"}),500
                
            else:
                jsonify({"error":"Username and password are required"}),400
        except Exception as e :
            print("Error:",e)
            jsonify({"error":"Internal server"}),500
        return render_template('login.html')
        

    if __name__ == '__main__':
        app.run()

    return app

