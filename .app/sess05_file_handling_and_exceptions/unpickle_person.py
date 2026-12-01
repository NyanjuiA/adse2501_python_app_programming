# Python script to get a person's details from a file (person.txt), deserialise
# them to a 'Person' using the pickle module and display them.

# Import the required modules
import pickle, os

# Variable to hold the path to the 'person.txt' file
file_path = os.path.abspath(os.path.join(os.getcwd(),"..","files","person.txt"))

# List that will hold all the 'Person' objects from the 'person.txt' file
persons = []

# Open the 'person.txt' file and read its contents
with open(file_path, "rb") as f:
   while True:
      try:
         unpickled_person = pickle.load(f)
         persons.append(unpickled_person)
      except EOFError:
         break # End of file reached

# Access and display the picked person's details/attributes
if persons:
   print("Details of the person in the 'person.txt' file:")
   print(f"-" * 60)
   for index, person in enumerate(persons, start=1):
      print(f"Person {index}. Name: {person.name}, Age: {person.age}, Gender: {person.gender}")
   print(f"-" * 60)

else:
   print("There are no persons in the 'person.txt' file.")