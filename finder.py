"""
Searches for an item in a database and returns the location, date and time. If the item is not found, it raises a ValueError.
"""
import sys
import argparse

HOME_DATABASE = """shoes,floor,8/23/23,10:00am
papers,cubbard,7/23/23,1:00am
picture frames,wall,6/23/23,10:00pm
tshirts,cubbard,1/13/23,9:00am
soccer balls,basket,2/9/22,12:00pm
kitchen tables,floor,3/23/23,4:00pm
cabinets,corner,5/30/23,10:30pm"""

def main(item_looking_for): 
    """ Takes in the name of an item inputted by the user and checks if the item is in the database.
    Args:
        item_looking_for(str): the name of the item that is being looked for in the database.
    Returns: 
         string:  that says where the item was found, when it was placed, and what time it was placed.
    Raises:
        ValueError: if the item is not found in the database, it raises a ValueError.
         
    """
    home_database_items = HOME_DATABASE.split("\n") #This splits the string into a list of strings
    for items in home_database_items:
        item_location = items.split(",")# This splits each string in the list into a list of strings by splitting them at commas.

        if item_location[0] == item_looking_for: #This checks if the first word in the list of strings is the same as the item that is being looked for.
            return(f"The {item_looking_for} were found in the {item_location[1]} and were placed there on {item_location[2]} at {item_location[3]}" )
            
    raise ValueError(f"Sorry, could not find your item named {item_looking_for} within the database")
        



def parse_args(args_list):
    """Takes a list of strings from the command prompt and passes them through as arguments
    
    Args:
        args_list (list) : the list of strings from the command prompt
        
    Returns:
        args (ArgumentParser)
    """

    parser = argparse.ArgumentParser() #Create an ArgumentParser object.
    
 
    parser.add_argument('object', type=str, help="Please enter the name that we are searching for.")
    
    args = parser.parse_args(args_list) #We need to parse the list of command line arguments using this object.
    
    return args

if __name__ == "__main__":
    
 

    arguments = parse_args(sys.argv[1:]) #Pass in the list of command line arguments to the parse_args function.
    
    print(main(arguments.object))