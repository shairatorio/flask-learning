from app import app
from flask import render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone
import os

# SQLALCHEMY_DATABASE_URI: Specifies the database location
# SQLALCHEMY_TRACK_MODIFICATIONS: Disables unnecessary change tracking for better performance.
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///event_database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize the Database
# Create a database object
try:
    os.makedirs(app.instance_path)
except OSError:
    pass

# Initialize the database object
db = SQLAlchemy(app)

# Defining a model, which represents a table in the database.
class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    event = db.Column(db.String(200), nullable=False)

with app.app_context():
    db.create_all()  # Create database tables

# Inserting Data into the Database
def add_event(event_description):
    new_event = Event(event=event_description)
    db.session.add(new_event)
    db.session.commit()
    
@app.route('/events', methods=['GET', 'POST'])
def events():
    if request.method == 'POST':
        add_event(request.form['eventBox'])
        return redirect(url_for('events'))
    
    events_list = Event.query.order_by(Event.date).all()
    return render_template('event_log.html', eventList=events_list)