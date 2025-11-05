from app import app
from flask import request, render_template, flash, redirect, url_for

app.secret_key = 'mysecretkey'

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if username != 'admin' or password != 'secret':
            error = 'Invalid Credentials. Please try again.'
        else:
            flash('You were successfully logged in')
            return redirect(url_for('login'))
        
    return render_template('login.html', error=error)