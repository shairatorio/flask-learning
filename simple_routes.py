from app import app

@app.route('/hello/<name>') # route decorator
def hello(name):
    return f'Hello {name}!' # return a string

@app.route('/blog/<int:number>') # route with integer parameter
def blog(number):
    return f'Blog Number: {number}' # return a string with the number

@app.route('/rev/<float:revNo>') # route with path parameter
def revision(revNo):
    return f'Revision Number: {revNo}' # return a string with the revision number