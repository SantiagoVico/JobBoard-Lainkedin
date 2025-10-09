import os

from flask import jsonify, flash, Flask, request,render_template, redirect, url_for, make_response
import mysql.connector
from flask_bcrypt import Bcrypt
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
import uuid
from datetime import datetime,timezone,timedelta
from functools import wraps
from datetime import datetime
from dotenv import load_dotenv

bcrypt = Bcrypt()
load_dotenv()
con=mysql.connector.connect(
    host=os.getenv('MYSQL_HOST'),
    user=os.getenv('MYSQL_USER'),
    password=os.getenv('MYSQL_ROOT_PASSWORD'),
    database=os.getenv('MYSQL_DB'),
    port='3306'
)
cursor=con.cursor()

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

    def token_required(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            token = request.cookies.get('jwt_token')

            if not token:
                return jsonify({'message': 'Token is missing!'}), 401

            try:
                data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])
                user_query = """SELECT * FROM user WHERE public_id=%s"""
                tmp = data["public_id"][0]
                cursor.execute(user_query, (tmp[0],))
                current_user = cursor.fetchall()
            except:
                return jsonify({'message': 'Token is invalid!'}), 401

            return f(current_user, *args, **kwargs)

        return decorated

    @app.route('/')
    def home():
        if con:
            fetch_job = """SELECT title, begining_date, post_date, location, description, min_salary, max_salary, skills_needed, job_title, working_time, advantages, contract_TYPE id_owner, id_company  FROM advertisement WHERE checked='yes';"""
            cursor.execute(fetch_job)
            fetch_job = cursor.fetchall()
            return render_template('home.html', info_job=fetch_job)
    
    @app.route('/login', methods=['GET','POST'])
    def login():
        if request.method=='POST':
            firstname=request.form.get('firstNameInput')
            lastname=request.form.get('lastNameInput')
            password=request.form.get('passwordInput')
            email=request.form.get('mailInput')
            confirm=request.form.get('confirmPasswordInput') 
            id = [firstname,lastname,email]
            signinbutton = request.form.get('SignUpInButton')

            if password != "" :
                hashed_password = bcrypt.generate_password_hash(password)
                id.append(hashed_password)

            if con :
                cursor = con.cursor()     
                if signinbutton=='SignIn' and id[2] != "" and password != "":
                    check_exist = """SELECT * FROM user WHERE email=%s;"""
                    cursor.execute(check_exist, (id[2],))
                    exist = cursor.fetchall()

                    check_password ="""SELECT password FROM user WHERE email=%s"""
                    cursor.execute(check_password, (id[2],))
                    db_hashed_password = cursor.fetchall()

                    if exist != [] or hashed_password==db_hashed_password:
                        query_public_id = """SELECT public_id FROM user WHERE email=%s"""
                        cursor.execute(query_public_id ,(id[2],))
                        user_public_id = cursor.fetchall()
                        token = jwt.encode({'public_id': user_public_id, 'exp': datetime.now(timezone.utc) + timedelta(hours=1)},app.config['SECRET_KEY'], algorithm="HS256")
                        response = make_response(redirect('http://127.0.0.1:5000/profile'))
                        response.set_cookie('jwt_token', token)
                        return response
                    
                    else :
                        flash("Incorrect email or password")

                elif signinbutton=='SignIn' :
                    flash("Incorrect email or password")

                else :
                    try:
                        if firstname!= "" and lastname!="" and email!="" and password!="":
                            check_exist = """SELECT * FROM user WHERE email=%s;"""
                            cursor.execute(check_exist, (id[2],))
                            exist = cursor.fetchall()
                            public_id = str(uuid.uuid4())
                            id.append(public_id)
                            
                            if (exist == [] and confirm == password) :
                                insert_query="""INSERT INTO user (name,lastname,email,password, public_id) VALUES(%s,%s,%s,%s,%s)"""
                                cursor.execute(insert_query, id)
                                con.commit()
                                cursor.close()
                                return redirect("http://127.0.0.1:5000/")
                            
                            elif (exist!= []) :
                                flash("Email already exists!")

                            elif(confirm!=password) :
                                flash("password don't match")
            
                        else:
                            flash("Username and password are required")

                    except Exception as e :
                        print("Error:",e)
                        jsonify({"error":"Internal server"}),500

            else :
                cursor.close()
                return jsonify({"message":"Failed to connect to database"}),500
        
        return render_template('login.html')
        
    @app.route('/admin', methods=['GET','POST'])
    @token_required
    def admin(current_user) :
        type_user = current_user[0][9]
        if type_user == 'admin' or type_user == 'comp':
            if con :
                fetch_job_unchecked_query = """SELECT title, begining_date, post_date, location, description, min_salary, max_salary, skills_needed, job_title, working_time, advantages, contract_TYPE id_owner, id_company  FROM advertisement WHERE checked='no';"""
                cursor.execute(fetch_job_unchecked_query, ())
                fetch_job_unchecked = cursor.fetchall()
                return render_template('admin.html',unchecked = fetch_job_unchecked)
            
            else :
                cursor.close()
                return jsonify({"message":"Failed to connect to database"}),500
            
        else :
            return redirect("http://127.0.0.1:5000/")
    
    @app.route('/company', methods=['GET','POST'])
    @token_required
    def company(current_user) :
        if con :

            cursor=con.cursor()
            owner_id = current_user[0][0]
            skills = """SELECT skill FROM SKILLS;"""
            cursor.execute(skills, ())
            skills_db = cursor.fetchall()

            adv_owner_query = """SELECT * FROM advertisement WHERE id_owner=%s;"""
            cursor.execute(adv_owner_query, (owner_id,))
            adv_owner = cursor.fetchall()

            if request.method=='POST':
                title=request.form.get('name')
                beginingDate=request.form.get('beginningDate')
                location=request.form.get('location')
                salary=request.form.get('salary')
                jobType = request.form.get('jobType')
                contracttype = request.form.get('contractType')
                description = request.form.get('description')
                skill = request.form.get('skill')
                print(skill)
                try:
                    date_post = datetime.now()
                    owner_id = current_user[0][0]
                    id = [title,beginingDate,location,description,salary,skills,jobType,contracttype,date_post,owner_id,'No']
                    insert_query="""INSERT INTO advertisement (title,begining_date,location,description,min_salary,skills_needed,job_title,contract_TYPE,post_date,id_owner,checked) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
                    cursor.execute(insert_query, id)
                    con.commit()
                    cursor.close()
                except Exception as e :
                    print("Error:",e)
                    jsonify({"error":"Internal server"}),500

            return render_template('enterprise.html',info = skills_db, owner = adv_owner)
        else :
            return jsonify({"message":"Failed to connect to database"}),500

    
    
    @app.route('/profile',methods=['GET','POST'])
    @token_required
    def profile(current_user) :
        return current_user        


    if __name__ == '__main__':
        app.run()

    return app

