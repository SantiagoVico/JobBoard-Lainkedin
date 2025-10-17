# T-WEB-501-STG_13

# DESCRIPTION
Here is a jobboard website named "lainkedin". This is a school project from EPITECH.
Different accounts of companies can post any job offer that will be stored in a database.
Any user can apply to the different advertisement, and the companies will access user data only 
if the user applied to their advertisement.
An admin account can delete and verify any account or post.
It is develop with HTML, CSS and JS for the frontend, and all the backend is managed with Flask on python.

# Routing 
There is only 3 main routes :
 - Home (/) Where the job offer are shown. 
    If a user is connected, will display an apply button and a popup box where he can update his informations.
    If an admin is connected, he can delete the verified posts here.
    A company can't apply.
 - admin (/admin) The dashboard of the admin account. Where he can accept the recent post and tags (for the skill needed section). Only verify post and verify skills needed tags are shown to the other accounts. He can access to the home page by clicking the "Lainkedin" at the top left.
 - company (/company) The dashboard of the company account. Where he can post, update and manage the application to their announcement. An updated or new post will need admin approval before being shown. He can access to the home page by clicking the "Lainkedin" at the top left.

# PACKAGES 
To run this programm, you need the following python packages,can be install with :
pip install -r /path/to/requirements.txt
If not working, you can install them manually like this :
pip install <package_name> :
- os
- flask
- mysql.connector
- flask_bcrypt
- werkzeug.security 
- jwt
- uuid
- datetime
- functools 
- datetime
- dotenv 
- io 
- webbrowser

# TREE ORGANISATION

T-WEB-501-STG_13  
  
|\_\_\_\_\_flaskr (main application)  
|    |\_\_ static (js and css files)  
|    |\_\_ templates (HTML files)  
|\_\_\_\_ \_\_init\_\_.py (backend script)  
|\_\_\_\_ requirements.txt (necessary package for backend script)  
|\_\_\_\_ .env.exemple (Necessary data connexion must be enter here)  
|\_\_\_\_ docker-compose.yml (Script to initialize docker container (command : docker compose up --build))  
|\_\_\_\_ lainkedin.sql (database)  
|\_\_\_\_ README.md (All necessary info)  

# RUNNING
To run this project, you need to type in your python terminal :
To install package : pip install -r /path/to/requirements.txt
To initialize docker : docker compose up --build
To run the app : flask --app flaskr run

# DATABASE
In this project, there is an exemple of a DB to test the website.
The Database can be initiate in Docker with this command :

docker exec -i mysql-container mysql -uuser -ppassword name_db < data.sql

you have 3 types of account :
- user : can apply to the job offer
- company : can post,manage and delete their job offers
- admin : can delete or validate any user,company or job offer

for exempale, here are the id of the used user for test :
> USER
- id : john@dupond.com mdp: user
- id : user2@user2.com mdp: user2
- id : user3@user3.com mdp: user3

> COMPANY
- id : comp1@comp1.com mdp : comp1
- id : comp1@comp2.com mdp : comp2
- id : comp1@comp2.com mdp : comp3

> ADMIN
- id : admin@admin.com mdp : admin