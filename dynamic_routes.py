from app import app
from flask import redirect, url_for

@app.route('/admin')
def admin():
    return 'Welcome Admin!' # return a string

@app.route('/guest/<guestName>')
def guest(guestName):
    return f'Welcome Guest {guestName}!' # return a string with the guest name

# Use redirect() when you want to tell the browser to move to another route instead of staying on the current one.
# url_for() builds a URL dynamically using the name of a view function instead of hard-coding the URL path. You’ll use it when you need 
# to generate a link or redirect to another route in your app.

@app.route('/user/<name>')
def user(name):
    if name.lower() == 'admin':
        return redirect(url_for('admin'))
    else:
        return redirect(url_for('guest', guestName=name))