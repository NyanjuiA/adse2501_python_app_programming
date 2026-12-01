# Python script to get a person's details from the user, serialise and store them in the
# 'person.txt' file in the 'files' folder/directory using the pickle module

# Import the required modules
import pickle
import os
from person import Person

# Request/prompt the user for their name, age, and gender
name = input("Please enter your name: \n")
age = input("Please enter your age: \n")
gender = input("Please enter your gender using 'm' for male and 'f' for female: \n")

# Create/instantiate a Person object using the above details
user = Person(name, age, gender)

# Get the full path to the file to be created/appended
file_path = os.path.abspath(os.path.join(os.getcwd(),"..","files","person.txt"))

# Pickle the 'Person' object
with open(file_path, "ab") as file:
   pickle.dump(user, file)

print(f"The 'user' object has been picked successfully in:\n{file_path}")