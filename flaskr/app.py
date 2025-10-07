import os

from flask import Flask, render_template, jsonify, request
import mysql.connector
from flask_bcrypt import Bcrypt
import requests
from requests.structures import CaseInsensitiveDict
from decouple import config


bcrypt = Bcrypt()
con=mysql.connector.connect(
    host='localhost',
    user='root',
    password='',
    database='lainkedin'
)

def email_is_valid(email: str):
    url = f"https://api.emailvalidation.io/v1/info?email={email}"

    headers = CaseInsensitiveDict()
    headers["apikey"] = config("API_KEY")

    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        json_resp = response.json()
        format_valid = json_resp["format_valid"]
        mx_found = json_resp["mx_found"]
        smtp_check = json_resp["smtp_check"]
        state = json_resp["state"]

        return format_valid and mx_found and smtp_check and state == "deliverable"

    return False

def get_tables():
   cursor=con.cursor()
   cursor.execute("SHOW TABLES;")
   tables=cursor.fetchall()
   cursor.close()
   table_names=[table[0] for table in tables]
   return jsonify({"tables":table_names}),200


def register_user(data):
    try:
        first_name =data.get('first_name')
        last_name =data.get('last_name')
        email =data.get('email')
        password=data.get('password')

        if email_is_valid(email) == False :
            return jsonify({"error":"Invalid email"}),500
        
        if first_name and password and last_name and email:
            hashed_password = bcrypt.generate_password_hash(password).decode
            if con:
                cursor=con.cursor()
                insert_query="INSERT INTO user (name,lastname,contact,password) VALUES(%s,%s,%s,%s)"
                cursor.execute(insert_query, (first_name, last_name, email, hashed_password))
                con.commit()
                cursor.close()
                con.close
                return jsonify({"message":"User registered successfully"}),201
            else :
                return jsonify({"message":"Failed to connect to database"}),500
                
        else:
            jsonify({"error":"Username and password are required"}),400
    except Exception as e :
        print("Error:",e)
        jsonify({"error":"Internal server"}),500