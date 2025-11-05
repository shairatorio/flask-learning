from app import app
from flask import render_template, request

@app.route('/form')  # route to display the form
def form():
    return render_template('form.html')  # render the form template

@app.route('/form_result', methods=['POST','GET'])  # route to handle form submission
def form_result():
    if request.method == 'POST':
        result = request.form  # get form data
        return render_template('form_result.html', result_form=result)  # render result template with form data
