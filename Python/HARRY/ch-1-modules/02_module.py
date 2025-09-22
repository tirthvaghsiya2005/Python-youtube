import pyjokes

joke = pyjokes.get_joke()
print(joke)
print("This is the second module.")


import os 
directory_path = '/'
contents = os.listdir(directory_path)
print("Contents of the directory:")