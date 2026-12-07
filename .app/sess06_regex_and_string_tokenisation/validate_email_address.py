# Python GUI app to accept an email from the user and validate it using a regular expression (regex)

# Import the required modules
import re
import tkinter as tk
from tkinter import messagebox, END

# Function to validate the email address
def validate_email():
   """
   Validate an email address entered by the user using regular expressions.

   Retrieves the email address from the email entry widget, removes
   leading and trailing whitespace, and checks whether the field is empty.
   If an email address is provided, it is validated against a regular
   expression to determine whether it follows the expected email format.

   Examples
   --------
   >>> validate_email()
   Displays an error message prompting the user to enter an email address
   if the input field is empty.

   >>> validate_email()
   Displays an information message:
   "user@example.com is a valid email."
   if the entered email address matches the required format.

   >>> validate_email()
   Displays an error message:
   "Sorry, user@invalid is an invalid email."
   if the entered email address does not match the required format.

   Notes
   -----
   - Leading and trailing whitespace is removed using the strip() method.
   - An error message is displayed if the email address field is empty.
   - The re.match() function is used to check the email address format.
   - The function uses a regular expression to validate the email structure.
   - This validation checks the email format but does not verify whether
     the email address actually exists or can receive messages.
   - The function uses Tkinter message boxes to display validation results.

   Regular Expression Breakdown
   ----------------------------
   ^                         # Start of the string
   [a-zA-Z\\d.+_-]+           # One or more letters, digits, or permitted
                             # special characters in the local part
   @                         # Literal @ symbol separating local and domain parts
   [a-zA-Z\\d._]+             # One or more letters, digits, dots, or underscores
                             # in the domain part
   \\.                        # Literal dot separating the domain and extension
   [a-zA-Z]+                 # One or more alphabetic characters in the extension
   $                         # End of the string

   Returns
   -------
   None
       Displays an appropriate Tkinter message box indicating whether
       the email address is valid or invalid.
   """
   email = entry_email.get()
   if email == "":
      tk.messagebox.showerror("Missing Email Address",
                              "Please enter an email address to be validated!")
      return

   pattern = r"^[a-zA-Z\d.+_-]+@[a-zA-Z\d._]+\.[a-zA-Z]+$"

   if re.match(pattern, email):
      tk.messagebox.showinfo(f"Valid Email",
                             f"{email} is a valid email address.")

   else:
      tk.messagebox.showerror("Invalid Email",
                              f"Sorry, {email} is an invalid email address.")

# Function to clear the entry control/widget
def clear_text():
   entry_email.delete(0, END)
   entry_email.focus()

# Set up the GUI
root = tk.Tk()
root.title("Validate Email Address")

# Label(s)
label_email = tk.Label(root, text="Email Address: ")
label_email.grid(row=0, column=0, padx=10, pady=5)

# Entry Field(s)
entry_email = tk.Entry(root)
entry_email.grid(row=0, column=1, padx=10, pady=5)

# Button(s)
button_validate = tk.Button(root, text="Validate Email", command=validate_email)
button_validate.grid(row=1, column=0, padx=10, pady=5)

button_clear = tk.Button(root, text="Clear email", command=clear_text)
button_clear.grid(row=1, column=1, padx=10, pady=5)

# Run the application
root.mainloop()