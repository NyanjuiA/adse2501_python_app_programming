"""
Module  defining the Person class
__author__ = "Nyanjui"
__version__ = "1.0"
"""
class Person:
   """
   Represents a person with a name, age and binary gender.

   Attributes:
      name (str): The name of the person.
      age (int): The age of the person in years.
      gender (str): The binary gender of the person.
   """

   # Constructor
   def __init__(self, name:str, age:int, gender: str) -> None:
      """
      Initialise a new Person object/instance.

      Args:
         name (str): The name of the person.
         age (int): The age of the person in years.
         gender (str): The binary gender of the person.
      """
      self.name = name
      self.age = age
      self.gender = gender

# Read about the pep8 and pep257 Python docstring standards