# sys is imported because it allows to use command line arguments, 
# that is, sys allows access to a vector of strings representing the arguments passed to the script
import sys
from datetime import datetime
import os
# space for variables
filename = sys.argv[1]
# presets
prefix = "ICCD823"
names = ["ZURITA","MARLON"]
group_project_status = False

# space for functions
def char_to_boolean(char):
    # very succint way of checking whether a y or n is true or false
    return char.strip().lower() == 'y'

def get_current_date():
    return datetime.today().strftime('%d-%m-%Y')

def is_group_project():
    type = input("is this a group project? (y/n): ")
    return char_to_boolean(type)

def is_presets():
    type = input("use presets? (y/n):")
    return char_to_boolean(type)
    
def get_names(project_type: bool):
    if project_type:
        number_of_people = int(input("how many people are in the group?: "))
        for i in range(number_of_people):
            name = input(f"enter SURNAME #{i+1}: ")
            names.append(name)
        return names
    else:
        name = input("enter your SURNAME: ")
        names.append(name)
        name = input("enter your NAME: ")
        names.append(name)
        return names
    
def change_filename(old_path):
    # folder of the old file
    folder = os.path.dirname(old_path)
    # basename is the filename.ext, base is the filename, extension is the extension...
    base, extension = os.path.splitext(os.path.basename(old_path))
    # '-'.join is used to print the array nicely
    new_name = f"{prefix}-{'-'.join(names)}-{get_current_date()}{extension}"
    new_path = os.path.join(folder, new_name)
    os.rename(old_path,new_path)
    print(f"renamed '{old_path}' → '{new_path}'")


# space for code
if is_presets():
    change_filename(filename)
else:
    names.clear()
    names = get_names(is_group_project())
    change_filename(filename)

# this line is added so the script doesn't close automatically

input("success, press any key to continue...")