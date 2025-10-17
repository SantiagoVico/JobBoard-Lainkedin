import os
from flask import jsonify, flash, Flask, request,render_template, redirect, make_response, send_file
import mysql.connector
from flask_bcrypt import Bcrypt
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
import uuid
from datetime import datetime,timezone,timedelta
from functools import wraps
from datetime import datetime
from dotenv import load_dotenv
from io import BytesIO
import webbrowser

#INITIALIZE CONNECTION TO DB AND ENCRYPTION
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
exp = datetime.now(timezone.utc) + timedelta(hours=1)
#INITIALIZE APP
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
        

    #INITIALIZE FUNCTION THAT'LL BE CALLED WHEN LOGED IN USER ARE REQUIRED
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
                response = make_response(redirect('http://127.0.0.1:5000/login'))
                response.set_cookie('jwt_token', '', expires=0)
                return response

            return f(current_user, *args, **kwargs)

        return decorated

    #DOWNLOAD FILE
    def download(user):
        if con :
            cursor=con.cursor()
            user_id = user[0][0]
            download_cv_query = """SELECT cv FROM user WHERE id=%s;"""
            cursor.execute(download_cv_query, (user_id,))
            cv = cursor.fetchall()
            con.commit()
            downloadname = str(user[0][1]) +"_"+str(user[0][2]) +".pdf"
            return send_file(BytesIO(cv[0][0]),download_name=downloadname, as_attachment=True)
        else :
            return render_template('failedconnexion.html')
    
    #GET ALL APLICANTS
    def getapplicants(id_adv) :
        if con :
            cursor=con.cursor()
            get_applicant_query ="""SELECT * FROM jobapp WHERE id_adv=%s"""
            cursor.execute(get_applicant_query, (id_adv,))
            id_applicants = cursor.fetchall()

            get_applicants_data_query = """SELECT name,lastname,email,cv FROM user WHERE id=%s"""
            applicants_data = []
            for i in range(len(id_applicants[0])) :
                cursor.execute(get_applicants_data_query, (id_applicants[0][i],))
                applicants_data.append(cursor.fetchall()[0])
            con.commit()
        return applicants_data

    #DELETE 
    def delete(id, type):
        get_id_query = ""
        query_delete = ""
        query_delete_job_app=""
        if con :
            cursor=con.cursor()
            if type == 'advertisement':
                query_delete = """DELETE FROM advertisement WHERE id_adv=%s;"""
                query_delete_job_app="""DELETE FROM jobapp WHERE id_adv=%s;"""
            if type == 'user' :
                query_delete = """DELETE FROM user WHERE id=%s;"""
                query_delete_job_app="""DELETE FROM jobapp WHERE id_people=%s;"""
                query_delete_adv = """DELETE FROM advertisement WHERE id_owner=%s;"""
                cursor.execute(query_delete_adv, (id,))
                query_delete_company = """DELETE FROM company WHERE id_owner=%s;"""
                cursor.execute(query_delete_company, (id,))
            
            cursor.execute(query_delete, (id,))
            cursor.execute(query_delete_job_app, (id,))
            con.commit()
    
    #APPLY JOB
    def apply (id_user,id_job) :
        if con :
            cursor=con.cursor()
            job_application_query ="""INSERT INTO jobapp (id_people,id_adv) VALUES (%s,%s)"""
            cursor.execute(job_application_query, (id_user,id_job))
            con.commit()

    #SEARCH BAR
    def searchbarfunc(content) :
        if con :
            if str(content)!= "None":
                cursor = con.cursor()
                keyword = content.split()
                get_job_query = """SELECT id_adv,title,location,description,skills_needed, contract_type, id_owner FROM advertisement WHERE checked='yes' ORDER BY id_adv DESC;"""
                cursor.execute(get_job_query)
                job = cursor.fetchall()
                #DATA COMPANY
                data_company_query ="""SELECT field_area,id_owner FROM company;"""
                cursor.execute(data_company_query)
                data_company = cursor.fetchall()
                for i in range(len(job)) :
                    for j in range(len(data_company)) :
                        if job[i][6] == data_company[j][1]:
                            tmp = list(job[i])
                            tmp.append(data_company[j][0])
                            job[i] = tuple(tmp)
                for i in range (len(job)):
                    fetch_company_query ="""SELECT name FROM user WHERE id=%s"""
                    cursor.execute(fetch_company_query, (job[i][6],))
                    comp = cursor.fetchall()[0][0]
                    tmp = list(job[i])
                    tmp[6] = comp
                    job[i] = tuple(tmp)
                compatible_job = []
                for i in range (len(keyword)) :
                    for j in range (0,len(job)) :
                        for k in range(len(job[j])) :
                            if str(keyword[i]).lower() in str(job[j][k]).lower() and job[j][0] not in compatible_job:
                                compatible_job.append(job[j][0])
                                break
                return compatible_job
            else :
                return []
        else :
            return []
        
    #FetchJob
    def fetch_job_func(id=[]):
        fetch_job = []
        cursor = con.cursor()
        #DATA COMPANY
        data_company_query ="""SELECT field_area,size,description,id_owner FROM company;"""
        cursor.execute(data_company_query)
        data_company = cursor.fetchall()

        if id==[] :
            fetch_job_query = """SELECT title, begining_date, post_date, location, description, min_salary, max_salary, skills_needed, job_title, working_time, advantages, contract_TYPE, id_owner, id_company, id_adv  FROM advertisement WHERE checked='yes' ORDER BY id_adv DESC;"""
            cursor.execute(fetch_job_query)
            fetch_job.append(cursor.fetchall())
            for i in range(len(fetch_job[0])) :
                for j in range(len(data_company)) :
                    if fetch_job[0][i][12] == data_company[j][3]:
                        tmp = list(fetch_job[0][i])
                        tmp.append(data_company[j])
                        fetch_job[0][i] = tuple(tmp)
            con.commit()
            for i in range (len(fetch_job[0])):
                fetch_company_query ="""SELECT name FROM user WHERE id=%s"""
                cursor.execute(fetch_company_query, (fetch_job[0][i][12],))
                comp = cursor.fetchall()[0][0]
                tmp = list(fetch_job[0][i])
                tmp[12] = comp
                fetch_job[0][i] = tuple(tmp)
                
        else :
            fetch_job_query = """SELECT title, begining_date, post_date, location, description, min_salary, max_salary, skills_needed, job_title, working_time, advantages, contract_TYPE, id_owner, id_company, id_adv FROM advertisement WHERE checked='yes' and id_adv=%s ORDER BY id_adv DESC;"""
            for i in range(len(id)) :
                cursor.execute(fetch_job_query, (id[i],))
                fetch_job.append(cursor.fetchall())

            for l in range(len(fetch_job)) :
                for j in range(len(data_company)) :
                    if fetch_job[l][0][12] == data_company[j][3]:
                        tmp = list(fetch_job[l][0])
                        tmp.append(data_company[j])
                        fetch_job[l][0] = tuple(tmp)
                con.commit()
            for i in range (len(fetch_job)):
                fetch_company_query ="""SELECT name FROM user WHERE id=%s"""
                cursor.execute(fetch_company_query, (fetch_job[i][0][12],))
                comp = cursor.fetchall()[0][0]
                tmp = list(fetch_job[i][0])
                tmp[12] = comp
                fetch_job[i][0] = tuple(tmp)
            
        return fetch_job

    #HOME PAGE
    @app.route('/',methods=['GET','POST'])
    def home():
        if con:
            cursor = con.cursor()
            redirect('http://127.0.0.1:5000/')
            token = request.cookies.get('jwt_token')
            applied_job=[]
            output = []
            type_user =""
            current_user=[]
    
            #GET TOKEN
            if token!=None:
                try :
                    applied_job_query = """SELECT id_adv FROM jobapp WHERE id_people=%s"""
                    data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])
                    user_query = """SELECT * FROM user WHERE public_id=%s"""
                    tmp = data["public_id"][0]
                    cursor.execute(user_query, (tmp[0],))
                    current_user = cursor.fetchall()[0]
                    cursor.execute(applied_job_query, (current_user[0],))
                    type_user=current_user[8]
                    tmp=cursor.fetchall()

                    for i in range (len(tmp)) :
                        applied_job.append(tmp[i][0])

                except:
                    response = make_response(redirect('http://127.0.0.1:5000'))
                    response.set_cookie('jwt_token', '', expires=0)
                    return response
    
            if request.method=='POST':    
                loginbutton = request.form.get('loginout')
                #CHECK IF LOGIN
                if loginbutton == "login" :
                    return redirect("http://127.0.0.1:5000/login")
                #CHECK IF LOGOUT
                if loginbutton == "logout" :
                    try:
                        response = make_response(redirect('http://127.0.0.1:5000'))
                        response.set_cookie('jwt_token', '', expires=0)
                        return response
                    except:
                        return jsonify({'message': 'Token is invalid!'}), 401
                    
                #IF SEARCH BAR
                searchbar = request.form.get('searchbar')
                id_job = searchbarfunc(searchbar)
                fetch_job = fetch_job_func(id_job)
                if searchbar :
                    for i in range(len(fetch_job)) :
                        if fetch_job[i][0] not in output :
                            output.append(list(fetch_job[i][0]))
                    for i in range(len(output)):
                        if output[i][14] in applied_job :
                            output[i].append(True)
                        else :
                            output[i].append(False)
                    return render_template('home.html', info_job=output,user=type_user,data_user=current_user)
                
                id_adv = ""
                check = ""
                #IF APPLY
                for i in range (len(fetch_job[0])) :
                    validbutton = request.form.get(str(fetch_job[0][i][14]))
                    if validbutton != None :
                        id_adv = fetch_job[0][i][14]
                        check = validbutton
                if id_adv !=  "" and check=="Apply" and token !=None:
                    apply (current_user[0],id_adv)
                    return redirect('http://127.0.0.1:5000/')
                
                if id_adv !=  "" and check=="Apply" and token ==None:
                    return redirect('http://127.0.0.1:5000/login')
                
                #IF DELETE
                for i in range (len(fetch_job[0])) :
                    deletebutton = request.form.get(str(fetch_job[0][i][14]))
                    if deletebutton == "Delete" :
                        id_adv = fetch_job[0][i][14]
                        check = deletebutton
                if id_adv !=  "" and check=="Delete" and token !=None:
                    delete (id_adv,"advertisement")
                    return redirect('http://127.0.0.1:5000/')
                
                #IF MySPACE
                MySpace = request.form.get('MySpace')
                if MySpace == "admin" :
                    return redirect('http://127.0.0.1:5000/admin')
                elif MySpace == "comp" :
                    return redirect('http://127.0.0.1:5000/company')
                
                #USER MySPACE
                logoutbttn = request.form.get('logout')
                if logoutbttn == 'logout':
                    try:
                        response = make_response(redirect('http://127.0.0.1:5000/'))
                        response.set_cookie('jwt_token', '', expires=0)
                        return response
                    except:
                        return jsonify({'message': 'Token is invalid!'}), 401

                updatebttn = request.form.get('editProfile')
                if updatebttn == 'editProfile':
                    email = request.form.get('email')
                    name = request.form.get('name')
                    lastname = request.form.get('Lastname')
                    file = request.files.get('cv')
                    if file :
                        cv = file.read()
                        update_query = """UPDATE user SET name=%s,lastname=%s,email=%s,cv=%s WHERE id=%s"""
                        cursor.execute(update_query,(name,lastname,email,cv,current_user[0]))
                        con.commit()
                    else :
                        update_query = """UPDATE user SET name=%s,lastname=%s,email=%s WHERE id=%s"""
                        cursor.execute(update_query,(name,lastname,email,current_user[0]))
                    return redirect('http://127.0.0.1:5000')

            #IF JOB IS APPLIED OR NOT
            output = fetch_job_func()[0]
            for i in range(len(output)):
                if output[i][14] in applied_job :
                    tmp = list(output[i])
                    tmp.append(True)
                    output[i] = tmp
                else :
                    tmp = list(output[i])
                    tmp.append(False)
                    output[i] = tmp
            return render_template('home.html',info_job=output,user=type_user,data_user=current_user)
        else :
            return jsonify({"message":"Failed to connect to database"}),500
    
   
    #LOGIN PAGE    
    @app.route('/login', methods=['GET','POST'])
    def login():
        #IF BUTTON PUSHED
        if request.method=='POST':
            #GET ALL DATA IN FORM
            firstname=request.form.get('firstNameInput')
            lastname=request.form.get('lastNameInput')
            password=request.form.get('passwordInput')
            email=request.form.get('mailInput')
            confirm=request.form.get('confirmPasswordInput') 
            id = [firstname,lastname,email]
            signinbutton = request.form.get('SignUpInButton')
            creation_date = datetime.now()

            #IF PASSWORD NOT EMPTY, CRYPT IT
            if password != "" :
                hashed_password = generate_password_hash(password)
                id.append(hashed_password)

            #IF CONNECTION TO DB
            if con :
                cursor = con.cursor()   
                #IF SignIn BUTTON PRESSED AND EMAIL AND PASSWORD NOT EMPTY  
                if signinbutton=='SignIn' and id[2] != "" and password != "":
                    #CHECK IF USER EXIST
                    check_exist = """SELECT * FROM user WHERE email=%s;"""
                    cursor.execute(check_exist, (id[2],))
                    exist = cursor.fetchall()
                    #CHECK IF PASSWORD MATCH
                    if exist!=[] :
                        check_password ="""SELECT password FROM user WHERE email=%s"""
                        cursor.execute(check_password, (id[2],))
                        db_hashed_password = cursor.fetchall()[0]
                        db_hashed_password = db_hashed_password[0]
                    #IF MATCH IN DB, CREATE JWT TOKEN AND REDIRECT TO PROFILE
                        if check_password_hash(db_hashed_password,password) :
                            query_public_id = """SELECT public_id FROM user WHERE email=%s"""
                            cursor.execute(query_public_id ,(id[2],))
                            user_public_id = cursor.fetchall()

                            query_type = """SELECT type_user FROM user WHERE email=%s"""
                            cursor.execute(query_type ,(id[2],))
                            user_type = cursor.fetchall()[0][0]
                            token = jwt.encode({'public_id': user_public_id, 'exp': datetime.now(timezone.utc) + timedelta(hours=1)},app.config['SECRET_KEY'], algorithm="HS256")
                            exp = datetime.now(timezone.utc) + timedelta(hours=1)
                            if user_type == "admin":
                                response = make_response(redirect('http://127.0.0.1:5000/admin'))
                            elif user_type=="comp" :
                                response = make_response(redirect('http://127.0.0.1:5000/company'))
                            else :
                                response = make_response(redirect('http://127.0.0.1:5000'))
                            response.set_cookie('jwt_token', token)
                            return response
                    #IF NO MATCH SHOW ERROR MESSAGE
                        else :
                            flash("Incorrect email or password")
                    else :
                            flash("Incorrect email or password")
                #IF EMAIL OR PASSWORD EMPTY, SHOW ERROR MESSAGE
                elif signinbutton=='SignIn' :
                    flash("Incorrect email or password")
                #IF SignUp BUTTON PRESSED
                if signinbutton=='SignUp' :
                    try:
                        if firstname!= "" and lastname!="" and email!="" and password!="":
                            check_exist = """SELECT * FROM user WHERE email=%s;"""
                            cursor.execute(check_exist, (id[2],))
                            exist = cursor.fetchall()
                            public_id = str(uuid.uuid4())
                            id.append(public_id)
                            id.append(creation_date)
                            iscompany = request.form.get('company')
                            if iscompany :
                                id.append('comp')
                            else :
                                id.append('None')
                            #CHECK IF DOES NOT ALREADY EXIST
                            if (exist == [] and confirm == password) :
                                insert_query="""INSERT INTO user (name,lastname,email,password, public_id,date_creation,checked,type_user) VALUES(%s,%s,%s,%s,%s,%s,'no',%s)"""
                                cursor.execute(insert_query, id)
                                query_public_id = """SELECT public_id FROM user WHERE email=%s"""
                                cursor.execute(query_public_id ,(id[2],))
                                user_public_id = cursor.fetchall()
                                token = jwt.encode({'public_id': user_public_id, 'exp': datetime.now(timezone.utc) + timedelta(hours=1)},app.config['SECRET_KEY'], algorithm="HS256")
                                if iscompany :
                                    select_new_id_query = """SELECT id FROM user WHERE email=%s"""
                                    cursor.execute(select_new_id_query ,(id[2],))
                                    select_new_id=cursor.fetchall()[0][0]
                                    add_company_query = """INSERT INTO company (name,id_owner) VALUES(%s,%s)"""
                                    cursor.execute(add_company_query ,(id[0],select_new_id))
                                    response = make_response(redirect('http://127.0.0.1:5000/company'))
                                else : 
                                    response = make_response(redirect('http://127.0.0.1:5000/'))
                                response.set_cookie('jwt_token', token)
                                con.commit()
                                cursor.close()
                                return response
                            #DISPLAY ERROR MESSAGE IF EXIST
                            elif (exist!= []) :
                                flash("Email already exists!")
                            #DISPLAY ERROR MESSAGE IF PASSWORD DON4T MATCH
                            elif(confirm!=password) :
                                flash("password don't match")
                        #DISPLAY ERROR MESSAGE IF EMPTY FILLED
                        else:
                            flash("Username and password are required")

                    except Exception as e :
                        print("Error:",e)
                        jsonify({"error":"Internal server"}),500

            else :
                cursor.close()
                return jsonify({"message":"Failed to connect to database"}),500
        
        return render_template('login.html')

    #ADMIN PAGE
    @app.route('/admin', methods=['GET','POST'])
    @token_required
    def admin(current_user) :
        type_user = current_user[0][8]
        #CHECK IF USER IS ADMIN
        if type_user == 'admin' :
            if con :
                #FETCH ALL UNCHECKED JOB
                fetch_job_unchecked_query = """SELECT title, begining_date, post_date, location, description, min_salary, max_salary, skills_needed, job_title, working_time, advantages, contract_TYPE, id_owner, id_company, id_adv  FROM advertisement WHERE checked='no';"""
                cursor.execute(fetch_job_unchecked_query, ())
                fetch_job_unchecked = cursor.fetchall()

                #FETCH ALL UNCHECKED SKILLS
                fetch_skills_unchecked_query = """SELECT * FROM SKILLS WHERE checked='no';"""
                cursor.execute(fetch_skills_unchecked_query, ())
                fetch_skills_unchecked = cursor.fetchall()

                #FETCH ALL USER
                fetch_user_query = """SELECT id,name,lastname,email,type_user,date_creation,checked FROM user;"""
                cursor.execute(fetch_user_query, ())
                fetch_user = cursor.fetchall()

                #FETCH DATA COMPANY
                fetch_company_query = """SELECT id_owner,field_area,size,description,name FROM company;"""
                cursor.execute(fetch_company_query)
                fetch_company = cursor.fetchall()

                for i in range(len(fetch_user)) :
                    if fetch_user[i][4]=="comp" :
                        for j in range (len(fetch_company)) :
                            if fetch_user[i][0] == fetch_company[j][0] :
                                tmp = list(fetch_user[i])
                                tmp.append(fetch_company[j])
                                fetch_user[i] = tuple(tmp)
                
                for i in range(len(fetch_job_unchecked)) :
                    for j in range (len(fetch_company)) :
                        if fetch_job_unchecked[i][12]==fetch_company[j][0] :
                            tmp = list(fetch_job_unchecked[i])
                            tmp[12] = fetch_company[j][4]
                            fetch_job_unchecked[i] = tuple(tmp)
                
                if request.method == 'POST' :
                    id_adv = ""
                    id_user=""
                    id_skill=""
                    check = ""
                    logoutbttn = request.form.get('logout')
                    if logoutbttn == 'logout':
                        try:
                            response = make_response(redirect('http://127.0.0.1:5000/'))
                            response.set_cookie('jwt_token', '', expires=0)
                            return response
                        except:
                            return jsonify({'message': 'Token is invalid!'}), 401
                    for i in range (len(fetch_job_unchecked)) :
                        validbutton = request.form.get(str(fetch_job_unchecked[i][14]))
                        if validbutton != None :
                            id_adv = fetch_job_unchecked[i][14]
                            check = validbutton
                    if id_adv !=  "" and check=="yes" :
                        valid_query = """UPDATE advertisement SET checked='yes' WHERE id_adv=%s"""
                        cursor.execute(valid_query, (id_adv,))
                        return redirect('http://127.0.0.1:5000/admin')
                    if id_adv !=  "" and check=="no" :
                        Reject_query = """DELETE FROM advertisement WHERE id_adv=%s"""
                        cursor.execute(Reject_query, (id_adv,))
                        return redirect('http://127.0.0.1:5000/admin')
                    
                    for i in range (len(fetch_skills_unchecked)) :
                        validbutton_name = str(fetch_skills_unchecked[i][1])+"_tag"
                        validbutton = request.form.get(validbutton_name)
                        if validbutton != None :
                            id_skill = fetch_skills_unchecked[i][0]
                            check = validbutton
                    if id_skill !=  "" and check=="yes" :
                        valid_query = """UPDATE SKILLS SET checked='yes' WHERE id_skill=%s;"""
                        cursor.execute(valid_query, (id_skill,))
                        return redirect('http://127.0.0.1:5000/admin')
                    if id_skill !=  "" and check=="no" :
                        Reject_query = """DELETE FROM SKILLS WHERE id_skill=%s"""
                        name_skills_query="""SELECT skill FROM SKILLS WHERE id_skill=%s"""
                        update_adv_query = """SELECT id_adv,skills_needed FROM advertisement;"""
                        cursor.execute(name_skills_query,(id_skill,))
                        name_skill = cursor.fetchall()[0][0]
                        cursor.execute(update_adv_query)
                        update_adv = cursor.fetchall()
                        for i in range (len(update_adv)) :
                            skills_adv = update_adv[i][1].split(", ")
                            updated_skills = ""
                            for j in range (len(skills_adv)) :
                                if skills_adv[j] == name_skill :
                                    del skills_adv[j]
                                else :
                                    updated_skills += skills_adv[j] +", "
                            updated_skills = updated_skills[:-2]
                            updated_adv = """UPDATE advertisement SET skills_needed=%s WHERE id_adv=%s"""
                            cursor.execute(updated_adv, (updated_skills,update_adv[i][0]))
                        cursor.execute(Reject_query, (id_skill,))
                        return redirect('http://127.0.0.1:5000/admin')
                
                    for i in range (len(fetch_user)) :
                        validbutton_name = str(fetch_user[i][0])+"_user"
                        validbutton = request.form.get(validbutton_name)
                        if validbutton != None :
                            id_user = fetch_user[i][0]
                            check = validbutton
                    if id_user !=  "" and check=="yes" :
                        valid_query_user = """UPDATE user SET checked='yes' WHERE id=%s;"""
                        cursor.execute(valid_query_user, (id_user,))
                        con.commit()
                        return redirect('http://127.0.0.1:5000/admin')
                    if id_user !=  "" and check=="no" :
                        delete(id_user, "user")
                        return redirect('http://127.0.0.1:5000/admin')
                

                return render_template('admin.html',unchecked_job = fetch_job_unchecked, unchecked_skills = fetch_skills_unchecked,user = fetch_user)
            
            else :
                cursor.close()
                return jsonify({"message":"Failed to connect to database"}),500
        #IF NOT ADMIN, REDIRECT ON HOME PAGE
        else :
            return redirect("http://127.0.0.1:5000/")
    
    #COMPANY PAGES
    @app.route('/company', methods=['GET','POST'])
    @token_required
    def company(current_user) :
        if con :
            type_user = current_user[0][8]
            #CHECK IF USER IS COMPANY
            if type_user == 'comp':
                cursor=con.cursor()
                owner_id = current_user[0][0]
                skills = """SELECT skill FROM SKILLS WHERE checked='yes' ORDER BY skill;"""
                cursor.execute(skills, ())
                skills_db = cursor.fetchall()
                
                adv_owner_query = """SELECT * FROM advertisement WHERE id_owner=%s ORDER BY id_adv DESC;"""
                cursor.execute(adv_owner_query, (owner_id,))
                adv_owner = cursor.fetchall()

                name_owner_query = """SELECT name,email FROM user WHERE id=%s;"""
                cursor.execute(name_owner_query, (owner_id,))
                tmp = cursor.fetchall()
                name_owner = tmp[0][0]
                contact=tmp[0][1]
                
                #GET ALL DATA FROM COMPANY
                data_comp_query = """SELECT * FROM company WHERE id_owner=%s"""
                cursor.execute(data_comp_query, (owner_id,))
                data = cursor.fetchall()[0]

                #COUNT POSTS
                count_query="""SELECT COUNT(id_adv) FROM advertisement WHERE id_owner=%s"""
                cursor.execute(count_query, (owner_id,))
                count_posts = cursor.fetchall()[0][0]

                if request.method=='POST':
                    logoutbttn = request.form.get('logout')
                    if logoutbttn == 'logout':
                        try:
                            response = make_response(redirect('http://127.0.0.1:5000/'))
                            response.set_cookie('jwt_token', '', expires=0)
                            return response
                        except:
                            return jsonify({'message': 'Token is invalid!'}), 401
                    submitbttn = request.form.get('submitbttn')
                    if submitbttn == 'submitbttn':
                        #GET ALL DATA FROM FORM
                        title=request.form.get('name')
                        beginingDate=request.form.get('beginningDate')
                        location=request.form.get('location')
                        min_salary=request.form.get('minSalary')
                        max_salary=request.form.get('maxSalary')
                        jobType = request.form.get('jobType')
                        contracttype = request.form.get('contract_selected')
                        description = request.form.get('description')
                        skill = request.form.get('skill')

                        # CHECK IF SKILLS ALREADY IN DB #
                        listSkill = skill.split(', ')
                        n = len(listSkill)
                        add_skills_query = """INSERT INTO SKILLS (skill,checked) VALUES (%s,'no')"""
                        query = """SELECT * FROM SKILLS WHERE skill=%s"""
                        for i in range (n) :
                            cursor.execute(query, (listSkill[i],))
                            exist = cursor.fetchall()
                            if exist == [] :
                                cursor.execute(add_skills_query, (listSkill[i],))
                        try:
                            #SEND JOB OFFER UNCHECKED IN DB
                            date_post = datetime.now()
                            owner_id = current_user[0][0]
                            id = [title,beginingDate,location,description,min_salary,skill,jobType,contracttype,date_post,owner_id,'No', max_salary]
                            insert_query="""INSERT INTO advertisement (title,begining_date,location,description,min_salary,skills_needed,job_title,contract_TYPE,post_date,id_owner,checked,max_salary) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
                            cursor.execute(insert_query, id)
                            con.commit()
                            cursor.close()
                        except Exception as e :
                            print("Error:",e)
                            jsonify({"error":"Internal server"}),500
                        return redirect('http://127.0.0.1:5000/company')
                    id_adv = ""
                    for i in range (len(adv_owner)) :
                        validbutton = request.form.get(str(adv_owner[i][0]))
                        if validbutton != None :
                            id_adv = adv_owner[i][0]
                            check = validbutton
                    if id_adv !=  "" and check=="Update" :
                        url = "http://127.0.0.1:5000/company/update/" + str(id_adv)
                        return redirect(url)
                    if id_adv !=  "" and check=="Delete" :
                        delete (id_adv,"advertisement")
                        return redirect('http://127.0.0.1:5000/company')
                    if id_adv !=  "" and check=="ManageApplication" :
                        url = "http://127.0.0.1:5000/company/application/" + str(id_adv)
                        webbrowser.open_new_tab(url)
                    
                    editprofile = request.form.get('editProfileBttn')
                    if editprofile == 'editProfileBttn':
                        #GET ALL DATA FROM FORM
                        field=request.form.get('fieldArea')
                        size=request.form.get('companySize')
                        location=request.form.get('location')
                        comp_desc=request.form.get('description')
                        update_comp_info_query = """UPDATE company SET field_area=%s,size=%s,description=%s,location=%s WHERE id_owner=%s"""  
                        info_update=[field,size,comp_desc,location,owner_id] 
                        cursor.execute(update_comp_info_query,info_update)
                        return redirect("http://127.0.0.1:5000/company")                

                return render_template('company.html',info = skills_db, owner = adv_owner, name=name_owner,email=contact,total_posts=count_posts,info_data=data)
            #IF NOT COMPANY OR ADMIN, REDIRECT HOME PAGE
            else :
                return redirect("http://127.0.0.1:5000/")
        else :
            return jsonify({"message":"Failed to connect to database"}),500

    
    @app.route('/company/update/<id>', methods=['GET','POST'])
    @token_required
    def update(current_user,id) :
        if con :
            cursor=con.cursor()
            type_user = current_user[0][8]
            skills = """SELECT skill FROM SKILLS WHERE checked='yes' ORDER BY skill;"""
            cursor.execute(skills, ())
            skills_db = cursor.fetchall()
            user=current_user[0][0]

            check_job_belong_to_user_query = """SELECT id_owner FROM advertisement WHERE id_adv=%s"""
            cursor.execute(check_job_belong_to_user_query,(id,))
            id_owner_adv = cursor.fetchall()[0][0]

            if type_user == 'comp' and user==id_owner_adv:
                autofill_query = """SELECT id_adv,title,begining_date,location,description,min_salary,max_salary,skills_needed,job_title,contract_TYPE FROM advertisement WHERE id_adv=%s"""
                cursor.execute(autofill_query,(id,))
                data_autofill = cursor.fetchall()[0]
                data_autofill = list(data_autofill)
                submitbttn = request.form.get('submitbttn')
                if request.method =="POST" and submitbttn == 'submitbttn':
                    title=request.form.get('name')
                    beginingDate=request.form.get('beginningDate')
                    location=request.form.get('location')
                    min_salary=request.form.get('minSalary')
                    max_salary=request.form.get('maxSalary')
                    jobType = request.form.get('jobType')
                    contracttype = request.form.get('contract_selected')
                    description = request.form.get('description')
                    skill = request.form.get('skill')
                    listSkill = skill.split(', ')
                    n = len(listSkill)
                    add_skills_query = """INSERT INTO SKILLS (skill,checked) VALUES (%s,'no')"""
                    query = """SELECT * FROM SKILLS WHERE skill=%s"""
                    for i in range (n) :
                        cursor.execute(query, (listSkill[i],))
                        exist = cursor.fetchall()
                        if exist == [] :
                            cursor.execute(add_skills_query, (listSkill[i],))
                    try:
                        #SEND JOB OFFER UNCHECKED IN DB
                        date_post = datetime.now()
                        owner_id = current_user[0][0]
                        id_update = [title,beginingDate,location,description,min_salary,skill,jobType,contracttype,date_post,owner_id,'No', max_salary,id]
                        insert_query="""UPDATE advertisement SET title=%s,begining_date=%s,location=%s,description=%s,min_salary=%s,skills_needed=%s,job_title=%s,contract_TYPE=%s,post_date=%s,id_owner=%s,checked=%s,max_salary=%s WHERE id_adv=%s"""
                        cursor.execute(insert_query, id_update)
                        con.commit()
                        cursor.close()
                        return redirect('http://127.0.0.1:5000/company')
                    except Exception as e :
                        print("Error:",e)
                        jsonify({"error":"Internal server"}),500
                        return redirect('http://127.0.0.1:5000/company')
                return render_template('update.html',info = skills_db, data_job=data_autofill)

            else : 
                return redirect("http://127.0.0.1:5000/company")
                
    
    @app.route('/company/application/<id>', methods=['GET','POST'])
    @token_required
    def application(current_user,id) :
        if con :
            cursor=con.cursor()
            type_user = current_user[0][8]
            user=current_user[0][0]
            check_job_belong_to_user_query = """SELECT id_owner,title FROM advertisement WHERE id_adv=%s"""
            cursor.execute(check_job_belong_to_user_query,(id,))
            id_owner_adv = cursor.fetchall()[0]
            title = id_owner_adv[1]
            id_owner_adv = id_owner_adv[0]
            if type_user == 'comp' and user==id_owner_adv:
                get_applicant = """SELECT id_people FROM jobapp WHERE id_adv=%s"""
                cursor.execute(get_applicant,(id,))
                id_applicants = cursor.fetchall()
                user_data=[]
                if id_applicants != [] :
                    user_data_query = """SELECT id,name,lastname,email,cv FROM user WHERE id=%s"""
                    for i in range(len(id_applicants)) :
                        cursor.execute(user_data_query,(id_applicants[i][0],))
                        tmp = cursor.fetchall()
                        user_data.append(tmp[0])
                return render_template("application.html",user=user_data,id_adv=id,title=title)
            else : 
                return redirect("http://127.0.0.1:5000/company")   

    @app.route('/download/<id>/<id_adv>',methods=['GET','POST'])
    def download_cv(id,id_adv) :
        if con :
            cursor = con.cursor()
            get_data_user = """SELECT id,name,lastname FROM user WHERE id=%s"""
            cursor.execute(get_data_user,(id,))
            user = cursor.fetchall()
            user_id = user[0][0]
            download_cv_query = """SELECT cv FROM user WHERE id=%s;"""
            cursor.execute(download_cv_query, (user_id,))
            cv = cursor.fetchall()
            con.commit()
            downloadname = str(user[0][1]) +"_"+str(user[0][2]) +".pdf"
            return send_file(BytesIO(cv[0][0]),download_name=downloadname, as_attachment=True)
        if id_adv ==0 :
            url = "http://127.0.0.1:5000/"
            return redirect(url)
        else :
            url = "http://127.0.0.1:5000/company/application/" + str(id_adv)
            return redirect(url)

    #RUN APP
    if __name__ == '__main__':
        app.run()

    return app

