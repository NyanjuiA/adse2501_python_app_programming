# Python script to demonstrate how to create, write, and read
# from files using pathlib for OS portability

# Import the require module
from pathlib import Path

# Function to create a file
def create_file(path: Path, content: str) -> None:
   """
   Creates a file at the given path and writes the specified content to it.

   :param path (Path): The path of the file to be created.
   :param content (str): The content to be written to the file.
   """
   # Ensure the parent directory exist
   path.parent.mkdir(parents=True, exist_ok=True)

   # Write contents with utf-8 encoding
   try:
      with path.open(mode="w",encoding='utf-8') as f:
         f.write(content)
      print("✔ File created and contents written to:\n{path}")
   except Exception as ex:
      print(f"❌ Failed to write to file:\n{ex}")

# Function to read the file
def read_file(path: Path) -> None:
   """
   Reads and prints the contents of the specified file.

   :param path (Path): The path of the file to be read.
   """
   try:
      with path.open(mode="r",encoding='utf-8') as f:
         content = f.read()
      print(f"\n🗒 File contens:\n{content}")
   except FileNotFoundError:
      print("❌ File not found")
   except Exception as ex:
      print(f"❌ Error reading file:\n{ex}")

# Get the current working directory
current_dir = Path.cwd()
print(f"Current working directory is:\n{current_dir}")

# Get the path to the files directory (one level up)
files_directory = current_dir.parent / 'files'
print(f"The path to the 'files' directory is:\n{files_directory}")

# Set the full path to the file
file_path = files_directory / "hello_os_portable.txt"
print(f"The full path to the file is:\n{file_path}")

# Content with emoji
content = "Hello 👋🏾👋🏾 from files in Python!!!\n"

# Create the file
create_file(file_path, content)

# Read the file
read_file(file_path)