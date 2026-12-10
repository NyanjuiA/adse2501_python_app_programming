"""
Python script to demonstrate a simple dummy webpage using Flask micro-framework

Author : Nyanjui
Date : 08 December 2026
"""

# -------------------------------------------------------------------
# Import the required module
# -------------------------------------------------------------------
from flask import Flask, request, make_response,redirect

# Declare and instantiate a Flask object
app = Flask(__name__)

# Set the route to the index/home page
@app.route('/')
@app.route('/index')
def home():
   return (f"<h1>Hello, World from Flask!</h1>"
           f"<p>Your browser is <b>{request.headers.get('User-agent')}</b></p>")


# Page/route to display the cookie's value
@app.route('/show-cookie')
def show_cookie():
   # Variable to hold a response
   answer = {"value": "48"}
   return f"<h1>Number stored in value is: {answer.get('value')}</h1>"

# Page/route to redirect to the Edulink website
@app.route('/redirect-edulink')
def redirect_edulink():
   return redirect("https://edulink.ac.ke")

# Set the entry point to your Python Flask web application
if __name__ == '__main__':
   app.run(debug=True)