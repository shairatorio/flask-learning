# pip install flask
from flask import Flask, render_template

app = Flask(__name__) # create Flask app object

# Use render_template() whenever you want to show a web page, not just raw text or JSON
@app.route('/')
def index():
    return render_template('index.html')

# import routes from other files
from simple_routes import *
from dynamic_routes import *
from cookies import *
from upload import *
from form import *
from login import *
from ORM_sqlalchemy import *

if __name__ == '__main__':
    app.run(debug=True)