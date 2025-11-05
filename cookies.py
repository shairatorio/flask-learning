from app import app
from flask import render_template, request, make_response

# Use request when you want to get input from the user or client.
# Use make_response() when the simple return statement is not enough, and you need customization of the HTTP response.
# Use render_template() whenever you want to show a web page, not just raw text or JSON.

@app.route('/set_cookie', methods=['GET', 'POST'])
def set_cookie():
    if request.method == 'POST':
        user = request.form['username']
        resp = make_response(render_template('cookie.html'))
        resp.set_cookie('userID', user)
        return resp
    
@app.route('/get_cookie')
def get_cookie():
    name = request.cookies.get('userID')
    return f'User ID stored in cookie is: {name}'