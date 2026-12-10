"""
Python script to act as a contact form for our Flask application.

This module defines the ContactForm class which provides the fields and
validation rules required for contacting us. The form collects the user's
name, email, and message/enquiry before submission

The form include:
  - user's names
  - user's email address
  - user's message/enquiry

Validation is performed using Flask-WTF and WTForm validators to ensure
that all required fields are completed, and are within the required length.

Author: Nyanjui
Date: 09-Dec-2026
"""

# -------------------------------------------------------------------
# Import the required module(s)
# -------------------------------------------------------------------
from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length

# Declare the ContactForm Class
class ContactForm(FlaskForm):
   """
   Represents the contact/enquiry form for our Flask application.

   This form collects the information required for submitting a
   contact message or enquiry to our organisation.

   It includes validation for mandatory fields, email address format,
   and maximum field lengths. The form also provides a Submit button for
   processing the submitted message/enquiry.
   """

   # Names Field
   txtNames = StringField('Name',
                          validators=[DataRequired(message='Please enter your name.'),Length(max=100)],
                          render_kw={
                             'placeholder': 'Enter your name',
                             'autofocus':True,
                             'title':'Please enter your name',
                             'tabindex':10
                          })
   # Email Field
   txtEmail = StringField('Email',
                          validators=[DataRequired(message='Please enter your email address.'),
                                      Email(message='Please enter a valid email address.'),
                                      Length(max=100)],
                          render_kw={
                             'placeholder': 'you@email.com',
                             'title':'Please enter your email address',
                             'tabindex':20
                          })

   # Message/Enquiry field
   txaMessage = TextAreaField(
      'Message/Enquiry',
      validators=[
         DataRequired(message='Kindly enter your message or enquiry.'),
         Length(max=5000)
      ],
      render_kw={
         'placeholder': 'Your message/enquiry here',
         'title': 'Kindly enter your message or enquiry',
         'tabindex': 30,
         'rows': 5
      }
   )

   # Submit button
   btnSubmit = SubmitField(
      'Send Message',
      render_kw={
         'title': 'Submit your contact enquiry',
         'tabindex': 40
      }
   )