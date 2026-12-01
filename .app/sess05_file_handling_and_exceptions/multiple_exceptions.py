# Python script to demonstrate how to handle multiple exceptions

try: # Code that may raise error(s)/exception(s)
   num_list = [3, 4, 5]
   # Try to print a number at an invalid index
   print(f"Value at index 7 is: {num_list[7]}")

   # Other possible exceptions:
   num_list + 5 # TypeError as you cannot sum an integer and a list
   num_list.remove(9) # ValueError as the list doesn't contain number 9

   # Attempt integer division by zero
   quotient = 12 / 0

# Handle the above exceptions
except IndexError:
   print(f"Error: the index you tried to access is out of range.")
except TypeError:
   print(f"Error: sorry you cannot  add an integer and a list.")
except ValueError:
   print(f"Error: sorry, the list doesnt contain number '9'.")
except ZeroDivisionError:
   print(f"Error: Attempted to divide by zero. Change the divisor/denominator "
         f"to a non-zero integer, e.g. 8")