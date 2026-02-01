'''
The if __name__ == "__main__" idiom is a common pattern used in Python scripts to determine
whether the script is being run directly or being imported as a module into another script.
'''

def name():
    print("DHRU Is MY Name ")

print(__name__)
if __name__ == "__main__": # in 79_Multi Threading.py, the name function it executed only 1 time
    name()
