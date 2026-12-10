"""
Python script to demonstrate a simple Flask micro-framework site

Author : Nyanjui
Date : 08 December 2026
"""

# -------------------------------------------------------------------
# Import the required module
# -------------------------------------------------------------------
from flask import Flask, request, make_response, redirect, render_template, flash, url_for

import secrets # Module used to generate the application's Secret key to protect from CSRF attacks

# -------------------------------------------------------------------
# Import our custom module(s)
# -------------------------------------------------------------------
from contacts_form import ContactForm

# Declare and instantiate a Flask object
app = Flask(__name__)

# Create the application's secret key
app.config['SECRET_KEY'] = secrets.token_urlsafe(32) # app_key = secrets.token_hex(18)

# Set the route to the index/home page
@app.route('/')
@app.route('/index')
@app.route('/home')
def index():
   # Display the site's home page
   return render_template("index.html")

# Set the route to the about page

# Set the route to the products page

# Set the route to the contacts page
@app.route('/contact',methods=['GET','POST'])
@app.route('/contacts',methods=['GET','POST'])
def contact():
   form = ContactForm()

   if form.validate_on_submit():
      names = form.txtNames.data
      email = form.txtEmail.data
      message = form.txaMessage.data

      # Process the enquiry here e.g.
      # save to database or send and email

      flash('Your message/enquiry has been submitted successfully!', 'success')
      return redirect(url_for('contact'))

   return render_template('contacts.html',form=form)


# Set the entry point to your Python Flask web application
if __name__ == '__main__':
   app.run(debug=True)