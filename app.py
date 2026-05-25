from flask import Flask
 
app = Flask(__name__)

@app.route('/')
def home ():
    return "CI/CD pipeline project running sucessfully"

app.run(host='127.0.0.1',port=5000)
