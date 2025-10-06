from flask import Flask, request,jsonify
from FrontEnd import create_app

app = Flask(__name__)

@app.route('/',methods=['GET'])

def home () :
    return jsonify({'message' : 'Hello Home page'})

if __name__ == '__main__' :
    app.run(debug='True')