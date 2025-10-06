# Function to print dictionary values given the keys
def print_values_of(dictionary, keys):
    for key in keys:
        print(dictionary[key]) #k was not defined

# Print dictionary values from simpson_catch_phrases
simpson_catch_phrases = {"lisa": "BAAAAAART!", 
                         "bart": "Eat My Shorts!", 
                         "marge": "Mmm~mmmmm", 
                         "homer": "d'oh!",  #Oh! was not a string 
                         "maggie": "(Pacifier Suck)"
                         }

print_values_of(simpson_catch_phrases,["lisa","bart","homer"]) #Tried to find a key that had all of the names, so we gave it a list.

'''
    Expected console output:

    BAAAAAART!
    Eat My Shorts!
    d'oh!

'''

