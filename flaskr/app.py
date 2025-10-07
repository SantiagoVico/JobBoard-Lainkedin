import os

from flask import Flask, render_template, jsonify, request
import mysql.connector
from flask_bcrypt import Bcrypt


bcrypt = Bcrypt()
con=mysql.connector.connect(
    host='localhost',
    user='root',
    password='',
    database='lainkedin'
)

def get_tables():
   cursor=con.cursor()
   cursor.execute("SHOW TABLES;")
   tables=cursor.fetchall()
   cursor.close()
   table_names=[table[0] for table in tables]
   return jsonify({"tables":table_names}),200


def register_user():
    try:
        data=request.get_json()
        username=data.get('username')
        password=data.get('password')

        if username and password:
            hashed_password = bcrypt.generate_password_hash(password).decode
            if con:
                cursor=con.cursor()
                insert_query="INSERT INTO user (contact,password) VALUES(%s,%s)"
                cursor.execute(insert_query, (username, hashed_password))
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